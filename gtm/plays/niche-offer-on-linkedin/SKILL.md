---
name: niche-offer-on-linkedin
description: "Use when a narrow niche is addressed on LinkedIn with a concrete low risk entry offer (a small first scope, then usage based or a retainer, the customer decides). Not when the offer needs a lot of explanation."
source: "gtm-goat-catalog/nischen-anbieter-linkedin"
source_version: 1
main_kpi: "Meetings per 100 accepted invitations"
efficiency_kpi: "Acceptance rate; replies per accepted invitation"
expected_range: "EXPECTED_RANGE (set from your own data or a published benchmark)"
min_n: MIN_ACCEPTED_INVITATIONS
stop_criterion: "Below MIN_MEETING_RATE after min_n accepted invitations: change offer or niche, not volume"
evidence_level: hypothesis
params:
  - name: niche
    description: "Industry + type of business + region + size"
    default: null
    source: "wissen:icp"
  - name: exclusions
    description: "Bad fit criteria (for example consumers only, pure resellers, advisers without their own delivery)"
    default: []
    source: "wissen:icp"
  - name: personas
    description: "Three roles per business, from your persona knowledge (for example owner, operations lead, purchasing)"
    default: null
    source: "wissen:persona"
  - name: entry_offer
    description: "A concrete, low risk entry offer with a number (for example a small first scope, then usage based or a retainer, the customer decides)"
    default: null
    source: "wissen:offer"
  - name: proof
    description: "One reference with a result number per message (at most one)"
    default: null
    source: "wissen:proof"
  - name: cadence_days
    description: "Wait days before each touch: invitation, message, last message. Set from your own data."
    default: CADENCE_DAYS
    source: null
  - name: acceptance_window_days
    description: "How long to wait for an invitation to be accepted. Set from your own data."
    default: ACCEPTANCE_WINDOW_DAYS
    source: null
  - name: max_credits
    description: "Cost cap per paid column run"
    default: null
    source: null
tools: [get_playbook, wissen_asset_list, wissen_asset_get, list_personas, workspace_table_create, workspace_table_add_source, workspace_table_run_source, list_runs, workspace_table_add_column, workspace_table_preflight, workspace_table_run_column, workspace_table_get, list_blacklist, create_sequence, update_sequence, get_sequence, preview_sequence_for_lead, enroll_preflight, release_sequence_leads, list_enrollments, list_senders, get_campaign_stats, get_funnel, get_reply_rate_breakdown]
cost: "Sourcing and the fit check per business are paid, LinkedIn sending uses no credits; preflight before every run, every run with max_credits."
steps:
  - id: offer
    title: "Pin the entry offer and the proof in Wissen"
    tools: [get_playbook, wissen_asset_list, wissen_asset_get, list_personas]
    gate: "The offer asset names a low risk entry offer with a number; the proof asset has a proven result number"
    check: "Read the offer back in one sentence: what does the business get first, what afterwards, who decides?"
    on_error: "No low risk entry possible → this play does not fit; check vertical-email-with-buying-signal"
  - id: source_fit
    title: "Source businesses of the niche and check fit hard"
    tools: [workspace_table_create, workspace_table_add_source, workspace_table_run_source, list_runs, workspace_table_add_column, workspace_table_preflight, workspace_table_run_column]
    gate: "Dry run on SAMPLE_ROWS rows; fit gate column \"true\"/\"false\" with all exclusions as false"
    check: "Read SAMPLE_ROWS true businesses: they deliver the service themselves, size in range, no exclusion criterion"
    on_error: "Many resellers or advisers in the result → narrow the source, do not continue with a loose gate"
  - id: people
    title: "Three personas per business with a LinkedIn profile"
    tools: [workspace_table_add_column, workspace_table_run_column, workspace_table_get]
    gate: "At least 1 person per business with a LinkedIn URL and a matching role"
    check: "Read SAMPLE_ROWS people: role = persona, formal salutation with last name filled"
    on_error: "No LinkedIn URL → do not enroll the person"
  - id: sequence
    title: "Three touches: invitation with the offer → reference + offer + question → a short last question"
    tools: [create_sequence, update_sequence, get_sequence, list_senders]
    gate: "stop_on_reply true, release_mode per workspace stance (default auto), invitation within the platform's character limit, NO link in cold messages"
    check: "get_sequence with simulate {connection_accepted:true}: touches on the planned days; formal salutation in all three"
    on_error: "Acceptance window missing → enrollment runs into nothing; set connection_accepted within_days"
  - id: enroll
    title: "Small batch, preview, approval"
    tools: [list_blacklist, enroll_preflight, preview_sequence_for_lead, release_sequence_leads, list_enrollments]
    gate: "enroll_preflight without alreadyEnrolled; first batch at most MAX_FIRST_BATCH; the preview stands in the result, approval per workspace stance"
    check: "list_enrollments: batch active, no duplicates, nobody who has already replied"
    on_error: "Remove duplicates or people who replied; never enroll twice"
  - id: measure
    title: "Measure acceptance, replies, meetings"
    tools: [get_campaign_stats, get_funnel, get_reply_rate_breakdown]
    gate: "Measure after MIN_DAYS_FIRST_READ days; judge only from min_n accepted invitations"
    check: "Note acceptance rate, replies per acceptance, meetings, and compare them with your own previous weeks"
    on_error: "Meetings not measurable per playbook → report the gap, use the workspace number only with a caveat"
---

# Niche offer on LinkedIn with a low risk entry

Runs natively in GTM GOAT; with any agent via the GTM GOAT MCP.
Start: [create a workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=niche-offer-on-linkedin), then connect your agent ([docs](https://www.cegtec.net/en/gtm-goat/docs/interfaces/connecting-agents/?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=niche-offer-on-linkedin)).

## Composition

Modules used, in order (the how lives in the module; this play adds only its own order, gates and parameters):

1. [01-knowledge-from-customer-data](../../modules/01-knowledge-from-customer-data.md): offer and proof pinned in Wissen
2. [02-playbook-and-workspace-map](../../modules/02-playbook-and-workspace-map.md): playbook and personas
3. [03-find-sources](../../modules/03-find-sources.md): businesses of the niche
4. [04-qualify-companies](../../modules/04-qualify-companies.md): hard fit gate with exclusions
5. [05-find-and-link-contacts](../../modules/05-find-and-link-contacts.md): three personas with LinkedIn URL
6. [07-copy-and-sequence](../../modules/07-copy-and-sequence.md): three LinkedIn touches
7. [08-enrollment](../../modules/08-enrollment.md): small batch, preview, approval
8. [09-reply-handling](../../modules/09-reply-handling.md): replies lead to the entry offer first
9. [10-measure-and-scale-winners](../../modules/10-measure-and-scale-winners.md): acceptance, replies, meetings

## Purpose

A provider with a narrow target group (specialist businesses of one industry) wins meetings
when the offer is concrete and **low risk** from the first message: a small first scope, then
usage based or a retainer, "you decide". No explanatory lecture, one reference number per
message, a yes or no question as the call to action.

## What this play adds to the modules

- **Fit criteria.** Good fit: delivers the service itself, a minimum size, capacity for new
  projects. Out: consumers only, pure resellers or manufacturers, advisers without delivery.
- **Sequence shape.** `create_sequence` (linkedin, graph): `already_connected` branch →
  invitation (reference number + entry offer + question, within the character limit) →
  `connection_accepted within_days: acceptance_window_days` → message (a second reference number,
  the offer, "May I send it to you?") → last message ("Not a fit? No problem. Otherwise a short
  yes is enough."). `update_sequence({stop_on_reply: true})`; sender via `list_senders`.
- **Replies.** The reply draft leads to the entry offer first; a meeting only for volume or
  contract questions.

## Never

- Enroll a person twice into the same sequence, or anyone who has replied.
- Switch off `stop_on_reply`.
- Go past the suppression list (fail closed).
- Put links into cold messages; the link comes only in the approved reply draft.
- Use informal address or "Hi <first name>"; formal salutation with last name.
- Use more than one reference number per message, or a number not in the proof asset.

## Example

(Invented niche.) Acme brokers qualified jobs to plumbing businesses in one country. Offer: "the
first few requests from your region at a reduced scope, then per request or a framework
agreement, you decide." Source → fit gate (wholesalers and planning offices false) → three
personas with LinkedIn URL → invitation, message, last message → first batch → preview →
approval → after the minimum days compare acceptance, replies and meetings with your own
previous weeks.

## Done when

- Offer and reference stand in Wissen and are used verbatim.
- Fit gate checked by sample; only people with a LinkedIn URL enrolled.
- Sequence: three touches, acceptance window set, stop_on_reply, release_mode per stance.
- First batch approved; measurement date noted with an owner.
