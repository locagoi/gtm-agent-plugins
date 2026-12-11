---
name: vertical-email-with-buying-signal
description: "Use when one clearly defined industry is addressed by email and there is a provable buying signal, a proven benefit and a reference: hard qualification, three personas, a short email sequence per persona. Not when only a signal without industry logic exists or LinkedIn is the channel."
source: "gtm-goat-catalog/vertikale-email-mit-kaufsignal"
source_version: 1
main_kpi: "Positive replies per contacted person, per cohort"
efficiency_kpi: "Messages per positive reply; credits per qualified company"
expected_range: "EXPECTED_RANGE (set from your own data or a published benchmark)"
min_n: MIN_N_CONTACTED
stop_criterion: "A cohort below MIN_POSITIVE_RATE after cohort_runtime_days, or its rate falls far below the first cohort: source a new cohort instead of more volume on the same list"
evidence_level: hypothesis
params:
  - name: industry
    description: "The ONE vertical (industry, region, size); no catch all target group"
    default: null
    source: "wissen:icp"
  - name: buying_signal
    description: "Event that shows need NOW (for example roles open in the affected department, a regulatory deadline, a system change); always PART of the industry logic, never alone"
    default: null
    source: "wissen:signal"
  - name: hard_criteria
    description: "Checkable minimum criteria per company (size, detected system, installed base) that exclude a company if missing"
    default: null
    source: "wissen:icp"
  - name: personas
    description: "Three roles per company: decision maker, functional owner, operational user"
    default: ["management", "head of the function", "operational lead"]
    source: "wissen:persona"
  - name: proven_benefit
    description: "A measurable benefit with a number (time saved, error rate, compliance), only from proven material"
    default: null
    source: "wissen:offer"
  - name: reference
    description: "Case study or reference customer as a magnet (anonymised without approval)"
    default: null
    source: "wissen:proof"
  - name: emails_per_persona
    description: "Emails per persona"
    default: EMAILS_PER_PERSONA
    source: null
  - name: spacing_days
    description: "Days between the emails. Set from your own data."
    default: SPACING_DAYS
    source: null
  - name: cohort_runtime_days
    description: "After this time the cohort's reply rate is judged and a new cohort may be sourced. Set from your own data."
    default: COHORT_RUNTIME_DAYS
    source: null
  - name: max_credits
    description: "Cost cap per paid column run"
    default: null
    source: null
tools: [get_playbook, wissen_asset_list, wissen_asset_get, list_personas, wissen_asset_create, workspace_table_create, workspace_table_add_source, workspace_table_run_source, list_runs, list_company_buying_signals, workspace_table_add_column, workspace_table_dependencies, workspace_table_preflight, workspace_table_run_column, workspace_table_get, find_leads_at_company, validate_email, list_blacklist, create_sequence, update_sequence, get_sequence, preview_sequence_for_lead, enroll_preflight, release_sequence_leads, list_enrollments, list_senders, get_campaign_stats, get_reply_rate_breakdown, get_funnel]
cost: "Source and hard qualification per company, contact search and email validation per person are paid; preflight before every run, every run with max_credits."
steps:
  - id: knowledge
    title: "Prove industry, signal, benefit and reference from Wissen"
    tools: [get_playbook, wissen_asset_list, wissen_asset_get, list_personas]
    gate: "One approved asset each for icp, signal, offer (with a number) and proof exists"
    check: "Quote the benefit number and the reference verbatim from the asset; invent nothing"
    on_error: "Warning asset_gap: if benefit number or reference is missing, build up to enrollment and name the gap in the result; never placeholders or invented numbers in the copy"
  - id: source
    title: "Source companies of the vertical, take the buying signal along"
    tools: [workspace_table_create, workspace_table_add_source, workspace_table_run_source, list_runs, list_company_buying_signals]
    gate: "list_runs shows more than 0 companies; the signal column is filled for a meaningful share"
    check: "Read SAMPLE_ROWS companies: all in the industry, the signal is real and recent"
    on_error: "The signal returns almost nothing: treat it as a bonus, not as the only source"
  - id: hard_qualification
    title: "Hard qualification as a gate"
    tools: [workspace_table_add_column, workspace_table_dependencies, workspace_table_preflight, workspace_table_run_column, workspace_table_get]
    gate: "Dry run on SAMPLE_ROWS rows, then live with max_credits; scalar gate column \"true\"/\"false\""
    check: "Read CHECK_ROWS true and CHECK_ROWS false companies: every hard criterion is evidenced in the reason"
    on_error: "Criterion not checkable (no data) → company false, do not guess"
  - id: people
    title: "Find three personas per qualified company and validate emails"
    tools: [wissen_asset_create, find_leads_at_company, workspace_table_add_column, workspace_table_run_column, validate_email]
    gate: "At least 1 person with a valid email per company; invalid or uncertain catch all drop out"
    check: "Read SAMPLE_ROWS people: role matches the persona, formal salutation with last name correct"
    on_error: "No person found → the company stays without enrollment; never write to generic info@ addresses"
  - id: copy
    title: "EMAILS_PER_PERSONA emails per persona, for example: signal reference → proven benefit → reference or case study → close"
    tools: [create_sequence, update_sequence, get_sequence, preview_sequence_for_lead, list_senders]
    gate: "Sequence with stop_on_reply true, release_mode per workspace stance (default auto), sender assigned; its own angle per persona"
    check: "preview_sequence_for_lead for 2 people per persona: formal, signal correct, no empty {{cell.*}} slots"
    on_error: "Empty slots → column missing or slot name wrong ({{cell.<column>}}); do not enroll the sequence"
  - id: enroll
    title: "Enroll a small batch, the human approves"
    tools: [list_blacklist, enroll_preflight, workspace_table_add_column, workspace_table_run_column, release_sequence_leads, list_enrollments]
    gate: "enroll_preflight without alreadyEnrolled; first batch at most MAX_FIRST_BATCH people; the preview stands in the result, approval per workspace stance"
    check: "list_enrollments: batch enrolled, no duplicates, nobody who has replied"
    on_error: "Remove duplicates or people who already replied, never enroll twice"
  - id: measure_depletion
    title: "Measure per cohort and detect depletion"
    tools: [get_campaign_stats, get_reply_rate_breakdown, get_funnel]
    gate: "First measurement after MIN_DAYS_FIRST_READ days at the earliest, cohort verdict after cohort_runtime_days"
    check: "Note the reply rate per cohort; if it falls far below the first cohort, source a new cohort"
    on_error: "No numbers per playbook available → report as a gap, do not infer from workspace totals"
---

# Vertical email with a buying signal

Runs natively in GTM GOAT; with any agent via the GTM GOAT MCP.
Start: [create a workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=vertical-email-with-buying-signal), then connect your agent ([docs](https://www.cegtec.net/en/gtm-goat/docs/interfaces/connecting-agents/?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=vertical-email-with-buying-signal)).

Related: [`plays/job-openings.md`](../../skills/plays/job-openings.md) covers hiring signals as a
source; this play uses a signal only inside an industry logic.

## Composition

Modules used, in order (the how lives in the module; this play adds only its own order, gates and parameters):

1. [01-knowledge-from-customer-data](../../modules/01-knowledge-from-customer-data.md): icp, signal, offer with a number, proof
2. [02-playbook-and-workspace-map](../../modules/02-playbook-and-workspace-map.md): playbook and personas
3. [03-find-sources](../../modules/03-find-sources.md): companies of the vertical, signal as a column
4. [04-qualify-companies](../../modules/04-qualify-companies.md): hard qualification as a gate
5. [05-find-and-link-contacts](../../modules/05-find-and-link-contacts.md): three personas per company
6. [06-qualify-and-enrich-contacts](../../modules/06-qualify-and-enrich-contacts.md): email validation
7. [07-copy-and-sequence](../../modules/07-copy-and-sequence.md): EMAILS_PER_PERSONA emails per persona
8. [08-enrollment](../../modules/08-enrollment.md): small batch, approval per stance
9. [10-measure-and-scale-winners](../../modules/10-measure-and-scale-winners.md): cohort measurement and depletion

## Purpose

**One** industry, a **real** buying signal, a **hard** qualification, three roles per company
and a short email sequence carrying a proven benefit and a reference. The play is the parametrised
version of the modules above with the settings that make the difference, plus the warning that
a list is depleted after some weeks.

## What this play adds to the modules

- **Signal inside the logic.** `list_company_buying_signals` feeds a column, not the only filter.
  Hypothesis: a hiring signal on its own (role → person → email), without industry logic, hard
  qualification and a proven benefit, brings few replies. Test it against your own baseline.
- **Hard criteria pattern.** Minimum size AND a detected system or roles open in the affected
  department. A criterion without data means false.
- **Copy shape.** One sequence per persona, `emails_per_persona` steps with `spacing_days`, for example with four steps:
  email 1 signal reference and problem, email 2 the proven benefit with its number, email 3 the
  reference or case study offered as a magnet ("May I send you the case study?"), email 4 a short
  close. Formal salutation with last name, no links in email 1. `update_sequence({stop_on_reply: true})`.
- **Cohorts, not volume.** After `cohort_runtime_days` judge the cohort. If the rate drops, source
  a **new cohort** (new region, new size band, fresh signal) instead of pushing the old list.

## Never

- Take a signal alone as the target group.
- Enroll the same person twice into the same sequence, or anyone who has replied.
- Switch off `stop_on_reply`.
- Go past the suppression list (fail closed); unsubscribes are final.
- Invent benefit numbers or references; use only what Wissen proves. No customer names without
  approval.
- Use informal address.
- Keep a depleted cohort running because it once worked.

Replies: sending or approval follows the workspace stance (see [module 09](../../modules/09-reply-handling.md)).

## Example

(Invented, neutral vertical.) "Tax advisory firms in one country, within a size band", signal
"open roles for accounting staff recently" (part of the logic: the staff shortage hits exactly
the process the offer relieves), benefit with a number from `wissen:offer`, reference from
`wissen:proof`. Source → signal column → hard qualification dry run then live → three personas
(partner, office lead, payroll lead) → validated emails → three sequences of EMAILS_PER_PERSONA emails, email
3 offers the case study → first batch → preview → approval → first read after the minimum days,
cohort verdict after the runtime.

## Done when

- Every email carries signal, proven benefit or reference from Wissen, checked by preview.
- The gate column provably filters (sample), only valid emails enrolled.
- Sequences: stop_on_reply, release_mode per stance, sender assigned; first batch approved.
- Cohort measurement dates noted with an owner.
