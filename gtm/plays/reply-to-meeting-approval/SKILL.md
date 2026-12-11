---
name: reply-to-meeting-approval
description: "Use when replies should turn into deals and meeting drafts for a human to approve (feed or Slack, CRM optional); extends reply-triage. Not when messages should be sent automatically."
source: "gtm-goat-catalog/antwort-zu-termin-freigabe"
source_version: 1
owner: platform
main_kpi: "Meetings per positive reply"
efficiency_kpi: "Hours from reply to approved draft"
expected_range: "EXPECTED_RANGE (set from your own baseline)"
minimum_n: MIN_N
stop_criterion: "unsubscribes produce drafts in the dry run, or the error rate stays above MAX_ERROR_RATE"
evidence_level: hypothesis
params:
  - name: channels
    description: "Reply channels the workflow listens to"
    default: ["email_replied", "linkedin_replied", "whatsapp_replied"]
  - name: positive_intents
    description: "Classifications that trigger a deal and a meeting draft"
    default: ["interested", "meeting_request"]
  - name: min_confidence
    description: "Below this confidence no deal is created automatically, only a feed card for review"
    default: MIN_CONFIDENCE
  - name: qualifying_question_first
    description: "Ask one fit question before proposing a meeting (useful for a broad ICP)"
    default: false
    source: "wissen:icp"
  - name: mirror_to_slack
    description: "Mirror the feed card into the workspace Slack as well"
    default: true
  - name: crm_push
    description: "Push the lead into the connected CRM after approval"
    default: false
  - name: auto_send
    description: "Send drafts without approval; follows the workspace stance, off by default"
    default: false
tools: [list_workflows, list_templates, install_workflow_template, set_reply_triage, get_playbook, list_integrations, create_workflow, add_workflow_step, run_workflow, diagnose_workflow_run, set_workflow_enabled, list_runs, list_recent_replies, list_deal_pipelines, create_deal, list_deals, create_feed_action, mirror_feed_card_to_slack, call_tool, get_funnel]
cost: "One agent run per reply (classification and draft, model tokens). Deal, feed card and Slack mirror cost nothing extra. CRM push runs through your own CRM access."
kpi: "Share of positive replies with a meeting within TARGET_DAYS_TO_MEETING days; time from reply to approved draft (target below TARGET_DRAFT_HOURS working hours)"
steps:
  - id: inventory
    title: "Read the existing reply workflows; the standard reply-triage is already there"
    tools: [list_workflows, set_reply_triage, get_playbook]
    gate: "It is clear which workflow listens to *_replied today; exactly ONE drafter per event"
    check: "list_workflows: reply-triage on, filter reply_source native_sequencer + external_tool + no_enrollment, all three channels; set_reply_triage without enabled reads the pre-sort"
    on_error: "Warning reply_triage_missing: reply-triage missing or off, name it in the result and keep building; never switch on a row the owner switched off"
  - id: extend
    title: "Append deal and meeting draft as follow-up steps (do not build a second drafter)"
    tools: [list_templates, install_workflow_template, add_workflow_step, list_deal_pipelines]
    gate: "The draft still goes through queue_reply_draft (approval or sending per workspace stance); a decide step separates positive from other"
    check: "Read the step order back: classification, decide (positive_intents, min_confidence), deal, feed card"
    on_error: "Warning duplicate_drafter (two workflows on the same event): name it in the result, keep building; do not switch off the duplicate yourself"
  - id: feed_slack
    title: "Feed card with the draft, optionally mirrored to Slack"
    tools: [add_workflow_step, create_feed_action, mirror_feed_card_to_slack, list_integrations]
    gate: "The card carries lead, reply, draft and an approve button; Slack only when connected"
    check: "A test card shows in the feed; the button runs through the normal send gates"
    on_error: "Slack not connected: feed only, not a failure"
  - id: dry_run
    title: "Dry run with one real positive and one negative reply"
    tools: [list_recent_replies, run_workflow, diagnose_workflow_run, list_runs]
    gate: "Positive dry run simulates deal and card; negative or unsubscribe produces no draft and no deal"
    check: "diagnose_workflow_run shows every step with input and output; no send tools in the run"
    on_error: "An unsubscribe produces a draft: fix the prompt or decide step, do NOT switch on"
  - id: go_live
    title: "Switch on and watch the first week"
    tools: [set_workflow_enabled, list_runs, list_deals]
    gate: "The dry run result is in the report; whether to switch on follows the workspace stance (warning no_go when no human watched)"
    check: "After a day: list_runs shows runs without errors; list_deals shows new deals with source positive_reply"
    on_error: "Warning error_rate_high (above MAX_ERROR_RATE of runs): diagnose_workflow_run, finding in the result; the workflow keeps running"
  - id: crm_measure
    title: "Optional CRM handover after approval; measure the effect"
    tools: [call_tool, get_funnel, list_deals]
    gate: "crm_push only when the param crm_push is true (workspace opt in); approval follows the workspace stance"
    check: "get_funnel: note meeting_intent and meeting_booked per week; name the gap 'effect per run' openly"
    on_error: "Warning crm_push_failed: mark the lead in the feed; never retry automatically"
---

# Reply, classification, deal and meeting draft for approval

Runs natively in GTM GOAT; with any agent via the GTM GOAT MCP. Start: [create a workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=reply-to-meeting-approval), then connect your agent as described in the repo README.

## Composition

This play composes these modules, in order:

- [09-reply-handling](../../modules/09-reply-handling.md)
- [10-measure-and-scale-winners](../../modules/10-measure-and-scale-winners.md)

## Purpose

Every positive reply should get a deal and a meeting draft within hours, which a human approves with one click, in the feed or in Slack, optionally with a CRM handover. The platform already installs the standard workflow **`reply-triage`** ("reply to draft for approval") in every workspace: it listens to `email_replied`, `linkedin_replied`, `whatsapp_replied` with the filter `reply_source: [native_sequencer, external_tool, no_enrollment]` (own sequencer, external tools, known lead without enrollment), classifies and queues a draft via `queue_reply_draft` for approval. It never sends. This skill **extends** that standard with deal, feed card, Slack and CRM instead of placing a second drafter next to it.

## Steps

1. **inventory**: `list_workflows` (reply workflows and their triggers), `set_reply_triage()` without `enabled` (reads the cheap pre-sort for out of office and bounces), `get_playbook(playbook_id)` for fit criteria and `auto_reply_enabled`.
2. **extend**: append to the existing `reply-triage` workflow with `add_workflow_step`: `decide` (options `positive` and `other` from intent and `min_confidence`), on `positive` an agent step with `create_deal(lead_id, pipeline_id, stage, source: "positive_reply")` (pipeline from `list_deal_pipelines`). Meeting draft: propose only real calendar slots; with `qualifying_question_first` ask one fit question first. The template `reply-to-meeting` (`install_workflow_template`) is manual only and books on its own; it is NOT meant here.
3. **feed_slack**: a `feed_notify` step (or `create_feed_action(lead_id, title, notify_slack)`) with reply, draft and approve button; a missed mirror is repaired with `mirror_feed_card_to_slack`. `list_integrations` shows whether Slack is connected.
4. **dry_run**: pick `list_recent_replies(intent: "interested", limit: 5)` and one unsubscribe, `run_workflow({chain_id, dry_run: true, context: {...reply event...}})`, `diagnose_workflow_run(run_id)`.
5. **go_live**: after the go, `set_workflow_enabled({chain_id, enabled: true})`; a day later `list_runs(source: "workflow")` and `list_deals`.
6. **crm_measure**: only with `crm_push: true` and after approval, through the workspace's own CRM tool (`call_tool`). Weekly `get_funnel` (meeting_intent, meeting_booked).

## Never

- This skill forces neither approval nor auto send: sending follows the workspace stance (`auto_send` or `auto_reply_enabled` on the playbook); the draft always runs through `queue_reply_draft` and the send gates.
- Never put a second drafter on the same event: double drafts, double deals.
- Never draft a reply to an unsubscribe or a clear no; the unsubscribe goes on the blacklist (fail closed).
- Never let a sequence continue after a reply: every reply stops the enrollment; never re-enroll someone who replied.
- Never invent meeting times; only slots from the connected calendar.
- Never switch on a workflow row that was switched off.
- Write in the formal register your market expects.
- CRM push only with `crm_push: true`; it cannot be undone, so name in the result what was pushed.

## Example

LinkedIn reply "Sounds interesting, send me more" to an engager sequence at Acme.

1. `reply-triage` classifies `interested` with high confidence and queues a draft via `queue_reply_draft`.
2. `decide` returns `positive`, then `create_deal({lead_id, pipeline_id, source: "positive_reply"})`.
3. Feed card "Reply from Mr Doe at Acme. Draft: 'Dear Mr Doe, thank you ... Would Tuesday morning or Thursday afternoon work for you?'" with an "Approve" button, mirrored to Slack.
4. A human approves; the message goes out through the normal send gates. `crm_push` is off, so no CRM step.
5. An unsubscribe "Please stop messaging me" in the dry run: no draft, no deal, a blacklist entry through the inbound path.

## Done when

- Exactly one reply workflow per event; the standard `reply-triage` is extended, not duplicated.
- Dry run checked for positive and negative; a human gave the go; the workflow is on.
- After a day, runs without errors, new deals visible, feed cards with an approve button.
- A weekly `get_funnel` check noted with owner and review date.

## Evidence

Evidence level: hypothesis. The platform records usage of this pattern, not its effect per run: no tool shows today how many runs led to a meeting (KPI gap). What works in your workspace is decided by the KPI above with your own numbers.
