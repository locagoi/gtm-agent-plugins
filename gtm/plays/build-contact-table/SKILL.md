---
name: build-contact-table
description: "Use when a table should turn a target group into enrolled leads: pool first, then every CONNECTED source in parallel merged by domain (0 hits → next source) → company gate → signal → contact cascade (pool → imprint → people search → mail pattern → enrichment provider) → validation → enroll."
source: "gtm-goat-catalog/tabelle-sauber-bauen"
source_version: 3
main_kpi: "Share of table builds whose preflight with expect enrolls_leads returns no findings"
efficiency_kpi: "Credits per enrolled lead, per stage"
expected_range: "EXPECTED_RANGE (set from your own data or a published benchmark)"
min_n: MIN_N_TABLES
stop_criterion: "A stage drops almost every row: stop the chain there, trace the cause one stage to the left, do not run the paid stages behind it"
evidence_level: hypothesis
params:
  - name: target_group
    description: "Industry, region and size of the companies; the company gate decides against it"
    default: null
    source: "wissen:icp"
  - name: persona
    description: "Role or roles of the person you write to (job_titles of the people search)"
    default: null
    source: "wissen:persona"
  - name: signal
    description: "The hook, for example an open sales role, with date and link"
    default: null
    source: "wissen:signal"
  - name: min_hits
    description: "Target volume. If the pool does not reach it, all connected live sources run in parallel for the gap. Set from your own data."
    default: MIN_HITS
  - name: signal_window_days
    description: "Maximum age of a signal. Set from your own data."
    default: MAX_SIGNAL_AGE_DAYS
  - name: max_people_per_company
    description: "Maximum contacts per company. Set from your own data."
    default: MAX_PEOPLE_PER_COMPANY
  - name: channel
    description: "Channel of the enroll column (email | linkedin | whatsapp)"
    default: email
  - name: salutation_style
    description: "formal = formal salutation with last name and without first name (in German: 'Sehr geehrter Herr/Frau <last name>')"
    default: formal
tools: [get_setup_status, workspace_schema_get, workspace_capabilities, workspace_tables_list, list_playbooks, list_sequences, get_sequence, wissen_asset_list, wissen_asset_get, workspace_table_create, workspace_table_add_source, list_runs, workspace_table_get, workspace_table_add_column, workspace_table_run_column, workspace_table_preflight, workspace_table_run_health, workspace_table_update, list_enrollments, list_blacklist, get_lead, playbook_table_link, preview_sequence_for_lead, get_campaign_stats, report_issue]
cost: "The pool source costs nothing; company gate, signal, people search, enrichment, validation and salutation are paid. The price per stage comes from workspace_table_preflight or run_column mode 'dry_run', never estimated; every paid run carries max_credits."
kpi: "Share of table builds without preflight blockers; command turns with errors during table builds"
steps:
  - id: orient
    title: "Orient before creating anything"
    tools: [get_setup_status, workspace_schema_get, workspace_capabilities, workspace_tables_list, list_playbooks, list_sequences, get_sequence, wissen_asset_list]
    gate: "Playbook id, sequence id, connected sources and enrichments and the Wissen assets ICP and persona are named with real ids from tool answers, or explicitly reported as missing (the ICP then comes from the user's sentence)"
    check: "No id is guessed; if a matching table already exists (workspace_tables_list with name: '<part of the name>', otherwise the list shows only 50), extend it instead of duplicating"
    on_error: "ICP or persona asset missing but the user's sentence names the target group ('IT support for trades businesses'): derive from it, state it as an assumption, keep building. Stop and ask only without any target group. Sequence missing: build up to enrollment"
  - id: source
    title: "Pool first: lookalike audience with pool contacts for the persona"
    tools: [workspace_table_create, workspace_table_add_source, list_runs, workspace_table_get]
    gate: "The lookalike preview (preview: true) names the expected number of companies and contacts; the run finished with more than 0 rows"
    check: "Read SAMPLE_ROWS company and SAMPLE_ROWS contact rows: industry, region and size match the ICP, role matches the persona; no duplicate domain"
    on_error: "Preview empty or off target: fix audience, seeds or filters; NO live source yet"
  - id: enough_hits
    title: "Gate: enough hits? Otherwise ALL connected sources in parallel into the same company table"
    tools: [workspace_capabilities, workspace_table_add_source, list_runs, workspace_table_get]
    gate: "Companies with a contact >= min_hits → continue without a live source. Otherwise the pool filter (source 'pool', no cost) AND every live source that workspace_capabilities lists under sources with connected: true (scraping = Google Maps, lead_sourcing, indeed_jobs, linkedin_jobs) run in parallel into the SAME company table, which deduplicates by domain; every paid source carries max_credits sized to its share of the gap"
    check: "The number per source is known (newly created / already present / without domain) and shown to the human; every source with 0 hits is named with a reason"
    on_error: "A source returns 0: loosen its terms or filters ONCE, otherwise take the next connected source and say why in the chat; never call a source without a provider (connected: false), name what it would unlock"
  - id: company_gate
    title: "Company gate: ICP check as a research agent column (company_research)"
    tools: [wissen_asset_get, workspace_table_add_column, workspace_table_run_column, workspace_table_get]
    gate: "Column icp (company_research, output_schema fits/reason/source) exists; every later paid column carries run_condition {column:'icp.passt', op:'equals', value:true}"
    check: "Sample of SAMPLE_ROWS via row_ids: the verdict matches your own view; the yes share is neither none nor all"
    on_error: "With all verdicts identical (all yes or all no) first check placeholders (empty input), then the rule in instructions; a row without evidence = fits false with a reason, not an error"
  - id: signal
    title: "Signal with date AND link, only behind the company gate"
    tools: [workspace_table_add_column, workspace_table_run_column, workspace_table_get]
    gate: "output_schema requires date and link; following columns gate on signal.im_fenster equals true"
    check: "In the sample of SAMPLE_ROWS every filled cell has a date within signal_window_days and a link that opens"
    on_error: "Without date or link the signal does not count; sharpen the instruction, do not loosen the gate"
  - id: person
    title: "Person as a cascade: pool → imprint/managing director → people search, each stage only for companies without a hit before"
    tools: [workspace_capabilities, workspace_table_create, workspace_table_add_column, workspace_table_run_column, workspace_table_get]
    gate: "Contact table (entity_binding 'lead') with relation 'firma' exists; the pool contacts from the lookalike source are in it; then pool_director → impressum_kontakt → research_people (waterfall leads-finder, only if connected), each stage gated on an EMPTY previous stage"
    check: "At most max_people_per_company rows per company, role matches the persona, every contact row has a filled relation to the company; the share pool vs live is known"
    on_error: "0 leads despite people hits: reduce the gate and required fields of the create_lead column to what the copy really needs"
  - id: email
    title: "Email: mail pattern before the enrichment provider (one waterfall column), then resolve_contact; never glue two addresses together"
    tools: [workspace_table_add_column, workspace_table_run_column, workspace_table_preflight, workspace_table_get]
    gate: "email_person carries waterfall [email-finder, fullenrich] (the provider only if connected, otherwise only email-finder); workspace_table_preflight reports no 'adressen_verklebt'; the send contact column has personal_email_column + company_email_fallback:true"
    check: "Sample of SAMPLE_ROWS: no cell contains two '@'; the email status of the send contact shows personal or company_fallback"
    on_error: "Delete the glue formula or never build it; the choice is made only by the resolve_contact column"
  - id: validation
    title: "Validate the chosen address and gate on 'valid'"
    tools: [workspace_table_add_column, workspace_table_run_column, workspace_table_run_health, workspace_table_get]
    gate: "Column email_check (category email_validation) exists; the enroll gate contains {column:'email_check.status', op:'equals', value:'valid'} (excludes catch_all)"
    check: "Read the distribution valid / invalid / catch_all / unknown; a high invalid share is traced one stage to the left (domain, pattern)"
    on_error: "Do not repair here; the cause usually sits in enrichment or the domain"
  - id: salutation
    title: "Salutation on a capable small model with a hard format gate"
    tools: [workspace_table_add_column, workspace_table_run_column, workspace_table_get, workspace_table_preflight]
    gate: "The salutation runs on the platform's capable small model tier (HAIKU), never the smallest; the enroll gate contains {op:'contains', column:'<salutation>', value:'<fixed opening of your formal salutation>'}; preflight without 'anrede_kleinstmodell' and 'anrede_ohne_formtor'"
    check: "All SAMPLE_ROWS samples: exactly one line, formal salutation with last name, no first name, no explanation, no prompt echo"
    on_error: "Many empty salutations: first run_health; the gate before it (address or validation) usually blocks; trace the cause one stage to the left"
  - id: history
    title: "History: whoever is already enrolled or has replied stays out"
    tools: [workspace_table_add_column, workspace_table_run_column, list_enrollments, list_blacklist, get_lead]
    gate: "Formula column history = '{{lead.status}}'; the enroll gate contains {column:'<history>', op:'equals', value:'pending'}"
    check: "Name the number of rows dropped by history and justify 3 of them with get_lead or list_enrollments; 0 drops for a known target group is suspicious"
    on_error: "Do not guess unclear status values; run get_lead on a sample row and align the gate to it"
  - id: enroll
    title: "Enroll: acceptance with a goal, then a small first batch"
    tools: [playbook_table_link, workspace_table_add_column, workspace_table_preflight, workspace_table_run_column, preview_sequence_for_lead, list_enrollments, get_campaign_stats]
    gate: "workspace_table_preflight(expect ['enrolls_leads']) returns findings = [] and the enroll_rail is the intended one"
    check: "First batch of at most MAX_FIRST_BATCH row_ids; list_enrollments shows exactly these leads; preview_sequence_for_lead renders a real message without an open placeholder"
    on_error: "Work through the findings and run preflight again; continue only with an empty list; report platform errors with report_issue"
---

# Build a contact table

Runs natively in GTM GOAT; with any agent via the GTM GOAT MCP.
Start: [create a workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=build-contact-table), then connect your agent ([docs](https://www.cegtec.net/en/gtm-goat/docs/interfaces/connecting-agents/?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=build-contact-table)).

Related: [`build-gtm-workflow`](../../skills/build-gtm-workflow/SKILL.md) explains the table model;
[`table-doctor`](../table-doctor/SKILL.md) examines a table built this way;
[`plays/job-openings.md`](../../skills/plays/job-openings.md) is a play that uses this recipe.

## Composition

Modules used, in order (the how lives in the module; this play adds only its own order, gates and parameters):

0. Shared step [orient](../../modules/_shared-steps.md#orient): read playbook, sequence and Wissen ids
1. [02-playbook-and-workspace-map](../../modules/02-playbook-and-workspace-map.md): link the table to the playbook
2. [03-find-sources](../../modules/03-find-sources.md): pool lookalike first, then all connected sources for the gap
3. [04-qualify-companies](../../modules/04-qualify-companies.md): ICP check and dated signal
4. [05-find-and-link-contacts](../../modules/05-find-and-link-contacts.md): contact cascade as lead rows linked to the company
5. [06-qualify-and-enrich-contacts](../../modules/06-qualify-and-enrich-contacts.md): email, validation, salutation, history
6. [08-enrollment](../../modules/08-enrollment.md): acceptance check, then a small first batch

## Purpose

Turn a target group into a table that enrolls reachable, checked contacts into a sequence,
**in a fixed order**: source → company gate → signal → person → email → validation →
salutation → history → enroll. Robust because order and gates are fixed; individual because
target group, persona and signal come from the workspace's Wissen.

## What this play adds to the modules

Three rules for **every** stage:

1. **Cost first:** `workspace_table_preflight` (whole chain) or `workspace_table_run_column`
   with `mode: 'dry_run'` (one column). Every paid live run carries `max_credits`.
2. **Gate left:** every paid column gets a `run_condition` that only points **left**, set when
   the column is created (an ungated column runs ungated once). A column in the wrong place is
   reordered with `workspace_table_update { "column_order": "dependency" }`, never deleted and
   recreated.
3. **Sample before volume:** about SAMPLE_ROWS rows via `row_ids`, read them with `workspace_table_get`,
   then the whole column in **one** call.

Play specific decisions per stage (the how is in the linked module):

- **Sources** ([03](../../modules/03-find-sources.md)): one lookalike source first; only below
  `min_hits` every connected live source in parallel into the same company table.
- **Company gate** ([04](../../modules/04-qualify-companies.md)): every later paid column gates on
  `icp.passt = true`.
- **Signal** ([04](../../modules/04-qualify-companies.md)): date and link required; following
  columns gate on `signal.im_fenster = true` (window = `signal_window_days`).
- **Person** ([05](../../modules/05-find-and-link-contacts.md)): cascade on the company table,
  cheapest first; gate only on what the copy reads, otherwise the play produces 0 leads.
- **Email, validation, salutation, history** ([06](../../modules/06-qualify-and-enrich-contacts.md)):
  enrollment gates on `email_check.status = 'valid'`, on the fixed opening of your formal
  salutation and on history `pending`.
- **Enroll** ([08](../../modules/08-enrollment.md)): `playbook_table_link` first, enroll column with
  `auto_run: false` and the triple gate, preflight with `expect: ['enrolls_leads']` returns
  `findings: []`, then a first batch of at most `MAX_FIRST_BATCH`.

The step by step recipe with every tool call is [recipe.md](recipe.md).

The acceptance check knows the traps of this recipe as rules (`adressen_verklebt`,
`anrede_ohne_formtor`, `anrede_kleinstmodell`, `versand_ohne_validierung`).

## Never

- Start with a live source; stop at 0 hits while a connected source is left; call a source
  without a provider.
- Glue two addresses together with a formula.
- Run the salutation on the smallest model tier or gate it only on `is_not_empty`.
- Enroll by email without a validation column and a gate on `valid`.
- Run a paid column without `max_credits`, without a sample, or in chunked calls.
- Accept a silent gate: trace empty cells one stage to the left with `workspace_table_run_health`.
- Put required conditions into lead creation that the copy does not read.
- Switch on `auto_run` for the enroll column before the first batch was read.
- Guess ids or column keys, or check around the product through a database.

## Example

"Tax firms in one region that opened a new office, a partner with email,
enrolled." Orient (ids from the answers) → lookalike preview and run; enough hits, so no live
source → ICP column, sample of SAMPLE_ROWS, whole column → signal column with date and link → contact
cascade, one or two people per company → email waterfall and `resolve_contact` → validation →
salutation with format gate → history → `playbook_table_link`, enroll column, preflight with no
findings → first batch, `list_enrollments` and `preview_sequence_for_lead` read → the human
approves the rest if the workspace stance requires it. All names invented.

## Done when

- `workspace_table_preflight` with `expect: ['enrolls_leads']` returns `findings: []`.
- Source order held, and the number per source is named.
- Every empty cascade stage is named with a reason.
- Every paid column gates left and ran with `max_credits`; `run_health` shows no unexplained
  skipped or failed rows.
- The first batch is enrolled and read; the human has the numbers per stage.
