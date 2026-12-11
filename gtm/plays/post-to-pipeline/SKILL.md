---
name: post-to-pipeline
description: "Use when someone wants to start post to pipeline (inbound led outbound): check people who react to posts on your own topic (your posts plus creators in your ICP) and reach them via LinkedIn and email; ONE question, then autonomous up to the draft. Not when it is only your own posts without email (own-post-engagers)."
source: "gtm-goat-catalog/post-to-pipeline"
source_version: 1
owner: platform
main_kpi: "Positive replies per contacted person per channel and CTA arm"
efficiency_kpi: "Credits per qualified person and minutes to finished draft"
expected_range: "EXPECTED_RANGE (set from your own baseline)"
min_n: MIN_N
stop_criterion: "the positive rate per channel stays below the lower end of EXPECTED_RANGE after MIN_N contacts"
evidence_level: hypothesis
params:
  - name: offer_and_target
    description: "The ONE input: what the workspace sells and to whom, in one sentence (optionally with website). Everything else the skill derives from it."
    default: null
  - name: website
    description: "Your own website, source for offer, ICP and tone"
    default: null
    source: "wissen:offer"
  - name: audience
    description: "ICP (industry, size, region), from the knowledge or derived from the website"
    default: null
    source: "wissen:icp"
  - name: persona
    description: "Roles that are addressed"
    default: null
    source: "wissen:persona"
  - name: topics
    description: "A handful of topic terms for which posts are read (your posts plus creators in your ICP)"
    default: []
    source: "wissen:offer"
  - name: region
    description: "Region as a hard gate (country or state)"
    default: TARGET_REGION
    source: "wissen:icp"
  - name: min_qualification_score
    description: "Minimum qualification score (platform scale) from which a person may enter the sequence"
    default: MIN_QUALIFICATION_SCORE
  - name: lead_magnet
    description: "Proposal for the soft CTA (community, playbook, benchmark); the human decides the copy"
    default: null
    source: "wissen:offer"
tools: [wissen_asset_list, wissen_asset_create, research_company, list_integrations, connect_integration, list_templates, apply_template, workspace_schema_get, workspace_table_get, workspace_table_add_source, workspace_table_run_source, workspace_table_schedule_source, list_runs, workspace_table_add_column, workspace_table_dependencies, workspace_table_preflight, workspace_table_run_column, create_sequence, update_sequence, get_sequence, list_workflows]
cost: "Sources, qualification and salutation cost credits per row; the email search runs only for qualified people. workspace_table_preflight names the cost BEFORE the run; the result shows it next to list and sequence. Building sends nothing."
kpi: "Positive replies per contacted person per channel and CTA arm (target at least TARGET_POSITIVE_RATE per cohort); time to finished draft below TARGET_DRAFT_MINUTES"
steps:
  - id: understand
    title: "Derive knowledge from ONE sentence (and the website) without asking back"
    tools: [wissen_asset_list, research_company, wissen_asset_create]
    gate: "Afterwards there is one asset each for icp, persona and offer (existing ones are used, missing ones created)"
    check: "The derived assumptions (ICP, persona, topics, region, magnet) are listed in the result; the human corrects afterwards, not before"
    on_error: "Website not readable: derive from the sentence and name the gap in the result, do NOT ask"
  - id: template
    title: "Install the template eigene-posts-engager-vernetzung (everything paused)"
    tools: [list_templates, apply_template, workspace_table_get]
    gate: "apply_template reports table (entity_binding lead), parked source and sequence"
    check: "workspace_table_get shows the columns engager, check, connection"
    on_error: "Template not applicable: create a table with entity_binding lead by hand and continue"
  - id: sources
    title: "Two sources: your own posts (profile_posts) plus topic posts by creators in your ICP (social_listening)"
    tools: [list_integrations, connect_integration, workspace_table_add_source, workspace_table_run_source, list_runs, workspace_table_schedule_source]
    gate: "list_runs shows the number of new rows per source (0 means warning source_empty in the result); the cadence is set anyway"
    check: "Read SAMPLE_ROWS rows: real people with position and company, not your own team, no duplicates"
    on_error: "No LinkedIn data account connected: put the connect_integration link in the result, leave the sources parked and build the remaining steps ANYWAY"
  - id: qualify
    title: "Gate: ICP, persona, region and no competitor, as a scalar gate column"
    tools: [workspace_table_add_column, workspace_table_dependencies, workspace_table_preflight, workspace_table_run_column]
    gate: "Dry run on SAMPLE_ROWS rows, the gate returns only \"true\" or \"false\"; every decision is justifiable against ICP, persona, region and competitors (the share of true is information in the result, not a gate)"
    check: "Read all SAMPLE_ROWS sample rows against the criteria (also when all are true or all false); people outside the region are false"
    on_error: "The gate never matches: formula column on the score and gate on it with equals"
  - id: email
    title: "Search an email address only for gate=true (person first, never a role address as a substitute)"
    tools: [workspace_table_add_column, workspace_table_preflight, workspace_table_run_column]
    gate: "run_condition of the email column = gate equals \"true\"; preflight cost in the result"
    check: "Sample: addresses belong to the person, not to a role mailbox"
    on_error: "No address found: the person stays in the LinkedIn arm, never guess"
  - id: sequence
    title: "Multichannel draft: LinkedIn (invitation without a pitch, question, soft CTA) plus an email arm with the magnet proposal"
    tools: [create_sequence, update_sequence, get_sequence]
    gate: "get_sequence shows stop_on_reply true and release_mode per workspace stance for BOTH channels; two CTA arms split evenly"
    check: "The simulation shows the touches; invitation below MAX_INVITE_CHARS characters without an offer; email in the formal register, referring to the TOPIC of the post"
    on_error: "release_mode differs from the workspace stance: update_sequence({release_mode}) per stance before anyone is enrolled"
  - id: replies
    title: "Install the reply workflow reply-triage (approval or auto reply per workspace stance)"
    tools: [list_workflows, apply_template]
    gate: "list_workflows shows reply-triage for the workspace"
    check: "The workflow sends nothing itself; auto_reply stays off"
    on_error: "Already present: do not create it twice"
  - id: result
    title: "Show the finished result: list with a signal per person, sequence draft, cost, open assumptions"
    tools: [workspace_table_get, get_sequence]
    gate: "The answer states the legal note (consent rules for email in your market), table and sequence IDs, number of qualified people, credits per preflight and what the human must approve"
    check: "Nothing was enrolled or sent; enrolling only follows approval per the workspace approval mode"
    on_error: "A step failed: show the result anyway and name the step with its reason"
---

# Post to pipeline: inbound led outbound

Runs natively in GTM GOAT; with any agent via the GTM GOAT MCP. Start: [create a workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=post-to-pipeline), then connect your agent as described in the repo README.

## Composition

This play composes these modules, in order:

- [01-knowledge-from-customer-data](../../modules/01-knowledge-from-customer-data.md)
- [02-playbook-and-workspace-map](../../modules/02-playbook-and-workspace-map.md)
- [03-find-sources](../../modules/03-find-sources.md)
- [06-qualify-and-enrich-contacts](../../modules/06-qualify-and-enrich-contacts.md)
- [07-copy-and-sequence](../../modules/07-copy-and-sequence.md)
- [08-enrollment](../../modules/08-enrollment.md)
- [09-reply-handling](../../modules/09-reply-handling.md)

## Purpose

Whoever reacts to a post on **exactly the topic** you sell is warm. This skill reads two sources, your own posts and topic posts by creators in your ICP, lets only matching people through a gate (ICP, persona, region, no competitor) and creates a multichannel draft: LinkedIn without a pitch, plus an email arm with a soft CTA (lead magnet as a proposal). It extends [own-post-engagers](../own-post-engagers/SKILL.md) with outside creators, a region gate, email and a reply workflow.

**Autonomous:** the human answers ONE question ("What do you sell, to whom?", optionally a website). The skill derives everything else and shows a finished result with its assumptions at the end; corrections come afterwards, not as questions in between.

## Legal note (show it in the result, before any approval)

Email marketing rules differ by country. In Germany, for example, email advertising needs prior express consent even between businesses (§ 7 (2) no. 2 UWG), with an exception only for existing customers (§ 7 (3) UWG). The skill creates the email arm as a draft and sends nothing; whether and on which legal basis anything is sent is decided by the human at approval.

## Steps

1. **understand**: `wissen_asset_list` (icp, persona, offer). If something is missing: `research_company` on your own domain, then `wissen_asset_create` for ICP, persona, offer. Derive the topic terms and the lead magnet proposal from the offer.
2. **template**: `apply_template({kind: "playbook", slug: "eigene-posts-engager-vernetzung", inputs: {...}})` (keys per `list_templates`). Everything arrives paused.
3. **sources**: `list_integrations`: is a LinkedIn data account connected? Then `workspace_table_add_source` with `profile_posts` (your profile) and `social_listening` (topic terms, posts in the ICP, reactors). Run each source ONCE with `workspace_table_run_source`, check `list_runs`, then `workspace_table_schedule_source`. Without an account: put the `connect_integration` link in the result, keep the sources parked, keep building.
4. **qualify**: qualification column against ICP, persona and region (platform scale), competitors always false, a formula column `gate` from it. Preflight, dry run on SAMPLE_ROWS rows, then live.
5. **email**: email search only with `run_condition` `gate equals "true"`. Person first; a role mailbox is no substitute for the person.
6. **sequence**: LinkedIn: `no_message_in_thread`, invitation without a pitch, `connection_accepted`, wait, conversation question, wait, soft CTA (two arms split evenly). Email arm for people with an address: refer to the topic of the post, never "you liked my post" as the hook, CTA = magnet proposal. `update_sequence({stop_on_reply: true})` (release_mode follows the workspace stance).
7. **replies**: `apply_template({kind: "workflow", slug: "reply-triage"})` if not present.
8. **result**: one answer: table (ID, number of people, number with gate=true, signal per person), sequence (ID, touches), cost per preflight, open assumptions, what needs approval.

## Never

- Never ask in between when the answer can be derived from the sentence, the website or the knowledge.
- Before the FIRST enrollment of a new sequence get exactly one confirmation; building sends nothing. The approval mode follows the workspace stance.
- Never switch off `stop_on_reply`; never bypass blacklist or unsubscribe.
- Never write to a role mailbox as a substitute for the person.
- Never pitch in the invitation, never flattery from a bare like.
- Write in the formal register your market expects.
- Never message competitors and never your own team.
- Replies: sending or approval follows the workspace stance.

## Example

Input: "Acme sells roof insulation to roofing businesses, acme.example.com."

1. ICP "roofing businesses, small to mid size", persona "owner, operations lead", topics "roof renovation, energy efficiency, insulation", magnet "renovation checklist", all stored as assumptions.
2. Template installed; sources own posts plus topic posts; the first run returns people.
3. Gate: part of them true (region and persona fit), emails found for some (cost per preflight).
4. LinkedIn plus email sequence as a draft, reply-triage installed.
5. Result with IDs, cost and "approval needed for N people".

## Done when

- Knowledge (ICP, persona, offer) exists, assumptions are named in the result.
- At least one source delivered more than 0 people OR the connect link is in the result.
- The gate separates traceably; email only for gate=true.
- Sequence (LinkedIn plus email) as a draft, stop_on_reply, approval mode per stance; reply-triage present.
- Nothing enrolled, nothing sent.

## Evidence

Evidence level: hypothesis. Built from [own-post-engagers](../own-post-engagers/SKILL.md) plus the post to pipeline motion. No workspace numbers are published here; what works in your workspace is measured by the KPI above.
