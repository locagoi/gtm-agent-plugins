---
name: own-post-engagers
description: "Use when someone posts on LinkedIn and wants to turn the people who react to their OWN posts into conversations: connect without a pitch, a conversation question, a soft CTA in an A/B test. Not for other people's profiles, audience search or cold email."
source: "gtm-goat-catalog/engager-eigene-posts"
source_version: 1
owner: platform
main_kpi: "Positive replies per contacted person per CTA arm"
efficiency_kpi: "Credits per contacted person"
expected_range: "EXPECTED_RANGE (set from your own baseline)"
min_n: MIN_N
stop_criterion: "the positive rate per arm stays below the lower end of EXPECTED_RANGE after MIN_N contacts per arm"
evidence_level: hypothesis
params:
  - name: profile
    description: "LinkedIn profile whose OWN posts are read (must be a connected account of the workspace)"
    default: null
  - name: audience
    description: "Who counts as a conversation partner (roles, industries, company size)"
    default: null
    source: "wissen:icp"
  - name: persona
    description: "Roles that are addressed"
    default: null
    source: "wissen:persona"
  - name: competitors
    description: "Companies or terms excluded as competitors (providers of the same service)"
    default: []
    source: "wissen:icp"
  - name: min_qualification_score
    description: "Minimum qualification score (on the ONE platform scale of the qualification column) from which a person may be enrolled"
    default: MIN_QUALIFICATION_SCORE
  - name: source_cadence
    description: "How often the profile source reads new posts"
    default: SOURCE_CADENCE
  - name: accept_window_days
    description: "How long to wait for the invitation to be accepted before the enrollment ends"
    default: MAX_ACCEPT_WINDOW_DAYS
  - name: days_between_messages
    description: "Wait between acceptance and question, and between question and CTA"
    default: WAIT_DAYS
  - name: cta_variants
    description: "Two soft CTAs (lead magnet and curiosity), split evenly. The defaults are example patterns: fill the angle brackets from your offer"
    default: ["May I send you <your playbook or guide> for <outcome>?", "May I send you the latest on <topic>?"]
    source: "wissen:offer"
  - name: max_credits
    description: "Cost cap per paid column run"
    default: null
tools: [get_playbook, wissen_asset_list, list_templates, apply_template, workspace_schema_get, workspace_table_create, workspace_table_add_source, workspace_table_run_source, workspace_table_schedule_source, list_runs, workspace_table_get, workspace_table_add_column, workspace_table_dependencies, workspace_table_preflight, workspace_table_run_column, list_blacklist, create_sequence, update_sequence, get_sequence, enroll_preflight, preview_sequence_for_lead, release_sequence_leads, list_enrollments, get_campaign_stats, get_reply_rate_breakdown]
cost: "Source, qualification and salutation cost credits per row; workspace_table_preflight shows the amount before every paid run, and every run carries max_credits. Sending through the sequence costs no credits."
kpi: "Positive replies per contacted person (target at least TARGET_POSITIVE_RATE per cohort), split by CTA arm"
steps:
  - id: orient
    title: "Check playbook, knowledge and your own LinkedIn account"
    tools: [get_playbook, wissen_asset_list, workspace_schema_get]
    gate: "The profile belongs to a connected LinkedIn account of the workspace AND an ICP asset exists"
    check: "Read ICP and persona back in two sentences and name them in the result"
    on_error: "Without your own account there is no signal and no invitation: have the account connected, do not continue with someone else's profile"
  - id: template
    title: "Install the template eigene-posts-engager-vernetzung (paused)"
    tools: [list_templates, apply_template, workspace_table_get]
    gate: "apply_template reports table (entity_binding lead), parked source, classification and sequence"
    check: "workspace_table_get shows the columns engager, check, connection; the sequence has release_mode per workspace stance (default auto)"
    on_error: "If the goal differs, build step by step: workspace_table_create with entity_binding lead"
  - id: source
    title: "Run the profile source ONCE by hand, then set the cadence"
    tools: [workspace_table_add_source, workspace_table_run_source, list_runs, workspace_table_schedule_source]
    gate: "list_runs shows the number of new rows for the source run (0 means warning source_empty); workspace_table_schedule_source runs anyway"
    check: "Read SAMPLE_ROWS rows: real people with position and company, no duplicates, not your own team"
    on_error: "Warning source_empty: check the posts (are there new posts of your own?), set the cadence anyway, warning in the result"
  - id: qualify
    title: "Qualification with threshold and competitor filter, then a scalar gate column"
    tools: [workspace_table_add_column, workspace_table_dependencies, workspace_table_preflight, workspace_table_run_column]
    gate: "Dry run on SAMPLE_ROWS rows; the gate column returns only \"true\" or \"false\"; the share of true is plausible (not none, not all)"
    check: "Read CHECK_ROWS true and CHECK_ROWS false rows: competitors are all false, a score at or above min_qualification_score only for ICP matches"
    on_error: "A gate on JSON via contains never matches: create a formula column for the field and gate on it with equals"
  - id: sequence
    title: "Sequence: invitation without a pitch, conversation question, soft CTA in an A/B test"
    tools: [create_sequence, update_sequence, get_sequence]
    gate: "get_sequence shows graph_mode, stop_on_reply true, release_mode per workspace stance (default auto), two CTA arms split evenly"
    check: "get_sequence with simulate {connection_accepted:true} shows the touches on day 0 and after each wait; invitation below MAX_INVITE_CHARS characters and without an offer"
    on_error: "release_mode differs from the workspace stance: update_sequence({release_mode}) per stance before anyone is enrolled"
  - id: enroll
    title: "Enroll column as the LAST column, gated, small batch"
    tools: [list_blacklist, enroll_preflight, workspace_table_add_column, workspace_table_run_column, list_enrollments]
    gate: "enroll_preflight shows no alreadyEnrolled for the batch; the first batch has at most MAX_FIRST_BATCH people"
    check: "list_enrollments shows the batch (paused only when the stance requires approval), no double enrollment"
    on_error: "Remove already enrolled or replied people from the batch; never enroll twice"
  - id: approval
    title: "A human checks the copy per person and approves"
    tools: [preview_sequence_for_lead, release_sequence_leads]
    gate: "The preview per person is in the result; if the workspace stance requires approval, the human approves exactly these lead_ids, otherwise the batch runs per stance"
    check: "list_enrollments: approved people active, the rest still paused"
    on_error: "If the stance requires approval and it is missing, the batch stays paused (warning approval_missing); adjust the copy and present it again"
  - id: measure
    title: "Measure per cohort and CTA arm after the wait"
    tools: [get_campaign_stats, get_reply_rate_breakdown, list_enrollments]
    gate: "At least MIN_CONTACTS_PER_ARM contacted people per arm, otherwise the verdict is 'unclear, extend'"
    check: "Note the positive rate per arm with a Wilson interval; a winner only when the intervals do not overlap"
    on_error: "No tool returns numbers per arm: report it as a gap, do not estimate"
---

# Engagers of your own posts: connect, then talk

Runs natively in GTM GOAT; with any agent via the GTM GOAT MCP. Start: [create a workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=own-post-engagers), then connect your agent as described in the repo README.

## Composition

This play composes these modules, in order:

- [02-playbook-and-workspace-map](../../modules/02-playbook-and-workspace-map.md)
- [03-find-sources](../../modules/03-find-sources.md)
- [06-qualify-and-enrich-contacts](../../modules/06-qualify-and-enrich-contacts.md)
- [07-copy-and-sequence](../../modules/07-copy-and-sequence.md)
- [08-enrollment](../../modules/08-enrollment.md)
- [10-measure-and-scale-winners](../../modules/10-measure-and-scale-winners.md)

## Purpose

People who react to your **own** LinkedIn posts are the warmest cold outreach there is. This skill turns them into conversations without pitching: first connect (no offer), then a real conversation question, only then a **soft** CTA (lead magnet or curiosity) whose two variants are tested evenly. It is the parameterised version of the play [thought-leader-engagement](../thought-leader-engagement/SKILL.md) and of the template `eigene-posts-engager-vernetzung`.

## Steps

1. **orient**: `get_playbook(playbook_id)`, `wissen_asset_list(type: "icp")` and `type: "persona"`, `workspace_schema_get`. The profile must belong to a connected LinkedIn account; only then does the signal `linkedin_post_engagement_on_ours` arise, and only then does the invitation go out from your own account.
2. **template**: `list_templates(kind: "playbook")`, then `apply_template(kind: "playbook", slug: "eigene-posts-engager-vernetzung", inputs: {...})` (keys per `list_templates`). Everything arrives paused. `workspace_table_get(table_id)` reads the setup back.
3. **source**: the source (`workspace_table_add_source`, type profile posts) runs ONCE via `workspace_table_run_source`; `list_runs(source: "table")` must show more than 0 rows. Only then `workspace_table_schedule_source({table, source_id, cadence: SOURCE_CADENCE})`.
4. **qualify**: qualification column against ICP and persona (it brings the platform scale; do not write your own scale into the prompt), competitor exclusion in the prompt (providers of the same service are always false). From it a formula column `gate` = `"true"` when the score is at or above `min_qualification_score` and no competitor. `workspace_table_preflight`, then `workspace_table_run_column({table, column_key, mode: "dry_run"})`, then live with `max_credits`. Then the salutation column (`{{cell.anrede}}`); `workspace_table_dependencies` must show salutation before the sequence.
5. **sequence**: `create_sequence` (channel linkedin, graph): `no_message_in_thread`, `already_connected`, invitation (no pitch, below MAX_INVITE_CHARS characters), `connection_accepted within_days: MAX_ACCEPT_WINDOW_DAYS`, wait WAIT_DAYS, thanks and conversation question (variants `ctrl` and `question`, split evenly), wait WAIT_DAYS, CTA with two **arms** (`arms`, split evenly, one messaging angle from the knowledge per arm), stop. Then `update_sequence({stop_on_reply: true})` (release_mode follows the workspace stance).
6. **enroll**: read `list_blacklist`, `enroll_preflight(lead_ids, playbook_id)`. Enroll column as the last column, `run_condition` on `gate equals "true"`, without auto_run. First batch of at most MAX_FIRST_BATCH people, `workspace_table_run_column({table, column_key, max_credits})`.
7. **approval**: show `preview_sequence_for_lead(sequence_id, lead_id)` for every person in the batch. If the workspace stance requires approval, only after the human's yes `release_sequence_leads(sequence_id, lead_ids)`; otherwise per stance.
8. **measure**: after the wait `get_reply_rate_breakdown(group_by: "variant", sequence_id, days: MEASURE_WINDOW_DAYS)` and `get_campaign_stats(days: MEASURE_WINDOW_DAYS)`. A winning arm only with non overlapping confidence intervals at CONFIDENCE_LEVEL.

## Never

- Never enroll a person twice in the same sequence; `enroll_preflight` before every batch.
- Never enroll people who already replied; automatic paths skip them, manual ones must too.
- Never switch off `stop_on_reply`: every reply ends the enrollment.
- Never bypass the blacklist; it is fail closed. An unsubscribe is final.
- Before the FIRST enrollment of a new sequence get exactly one confirmation; the approval mode follows the workspace stance. Creating sends nothing, only enrolling does.
- Never pitch in the invitation and never derive flattery from a bare like.
- Never a paid column run without `max_credits`.
- Replies: sending or approval follows the workspace stance (see [reply-to-meeting-approval](../reply-to-meeting-approval/SKILL.md)).
- Write in the formal register your market expects.
- Never message competitors and never your own team.

## Example

Workspace with the connected account of Acme's managing director, ICP "roofing businesses, small to mid size".

1. `apply_template({kind: "playbook", slug: "eigene-posts-engager-vernetzung", inputs: {...}})`; the keys of `inputs` come from `list_templates`; values are strings (competitors as a generic pattern, for example `"an agency, an outsourced SDR team"`).
2. `workspace_table_run_source({table_id, source_id})`, then `list_runs` reports the new rows. `workspace_table_schedule_source({table: "<table>", source_id, cadence: SOURCE_CADENCE})`.
3. Qualification dry run on SAMPLE_ROWS rows, then live with `max_credits`; part of the rows end on `gate = "true"`.
4. Sequence: invitation "Dear Mr Doe, I would be glad to connect." After the wait a curiosity question. Example pattern: "...does <the outcome> come mostly through referrals or through active outreach for you?" After the next wait CTA arm A, example pattern: "May I send you <your playbook or guide> for <outcome>?", and arm B a curiosity CTA.
5. The first batch is enrolled (paused); a human sees the previews and approves most of them.
6. After the wait both arms are far below MIN_CONTACTS_PER_ARM: **unclear, extend**.

## Done when

- The source runs on its cadence and delivered more than 0 rows at least once.
- The gate column separates traceably (sample read), competitors are false.
- Sequence: graph_mode, stop_on_reply, release_mode per workspace stance, two CTA arms split evenly.
- First batch approved by a human, `list_enrollments` shows it active, no duplicates.
- Measurement date with owner noted in the playbook or feed.

## Evidence

Evidence level: hypothesis. No workspace numbers, names or industries are published here; what works in your workspace is measured by the KPI above. Hypothesis: the rate depends on the reach of your own profile and may drop in later cohorts; which CTA arm wins can only be decided with enough positive replies per arm.
