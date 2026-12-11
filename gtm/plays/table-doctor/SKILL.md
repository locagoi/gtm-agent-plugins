---
name: table-doctor
description: "Use when an existing table delivers less than expected (empty or skipped cells, a chain that does not run by itself) or before enrolling from a table you did not build. Diagnoses read only, then proposes repairs. Not for building a new table."
source: "gtm-goat-catalog/tabellen-doktor"
source_version: 2
main_kpi: "Share of examined tables without preflight blockers after the repair"
efficiency_kpi: "Repairs per table until the preflight is clean"
expected_range: "EXPECTED_RANGE (set from your own data or a published benchmark)"
min_n: MIN_N_TABLES
stop_criterion: "The repair makes the preflight worse: stop, name the change, propose the way back"
evidence_level: hypothesis
params:
  - name: table
    description: "Name or id of the table to examine"
    default: null
  - name: goal
    description: "What the table should achieve, as preflight goals (fills_itself, runs_daily, enrolls_leads, complete_data)"
    default: [enrolls_leads]
tools: [workspace_tables_list, workspace_table_get, workspace_table_list_sources, workspace_table_preflight, workspace_table_run_health, list_runs, workspace_table_update, workspace_table_add_column, report_issue]
cost: "Diagnosis costs nothing (read only); a confirmed repair costs only on the next column run, capped with max_credits"
kpi: "Share of examined tables whose preflight shows no blocker after the repair"
steps:
  - id: read_graph
    title: "Read the graph: columns, gates, configuration"
    tools: [workspace_tables_list, workspace_table_get]
    gate: "The table is found unambiguously and its stages can be named in one sentence (source → gate → … → action)"
    check: "workspace_table_get with include ['config'] and limit 3: every column has a category, inputs and (for AI) a model; whatever is missing is already the first finding"
    on_error: "Warning table_ambiguous: with several hits take the best and state the assumption; with no hit the table is missing (technically impossible) → report the finding"
  - id: source_order
    title: "Check the source order: pool first, live only as a fallback"
    tools: [workspace_table_list_sources]
    gate: "Every live source (scraping, lead_sourcing, linkedin_jobs, indeed_jobs, generic_actor) comes AFTER a pool lookalike or pool source of the same table and is justified by a proven gap"
    check: "The list of sources with kind, cadence and cap exists; a live source without a pool source before it is noted as a finding"
    on_error: "Sources unreadable: report as a finding (report_issue), do not guess from cell values"
  - id: acceptance
    title: "Run the acceptance check with the goal the table should meet"
    tools: [workspace_table_preflight]
    gate: "workspace_table_preflight returned a list of findings (an empty one counts)"
    check: "Every finding is noted with rule, column and severity; blockers first. A suspicion without a matching rule is named as a suspicion"
    on_error: "Preflight fails: report the error text verbatim, do not continue on assumptions"
  - id: past_runs
    title: "Read past runs: what was REALLY lost, and why"
    tools: [workspace_table_run_health, list_runs]
    gate: "For every column with many skipped or failed rows a cause is named, traced to a column further left with real values"
    check: "The numbers from run_health roughly match list_runs (source table); a run cut off by budget is marked as such"
  - id: proposal
    title: "Present findings and a repair proposal"
    tools: []
    gate: "The proposal exists; if the repair was ordered or the workspace stance allows it, continue (otherwise warning repair_unconfirmed)"
    check: "Per finding the proposal names: what is, what it costs (rows, credits), which call fixes it and whether existing cells must be recomputed"
  - id: repair
    title: "Carry out the ordered repairs, then run the acceptance check again"
    tools: [workspace_table_update, workspace_table_add_column, workspace_table_preflight]
    gate: "A second workspace_table_preflight with the same expect: the fixed finding is gone"
    check: "No new finding appeared; workspace_table_get with include ['config'] shows the changed column as proposed"
    on_error: "The repair makes the preflight worse: warning preflight_worse, name the change, propose the way back in the result, stop rebuilding (loop guard)"
---

# Table doctor

Runs natively in GTM GOAT; with any agent via the GTM GOAT MCP.
Start: [create a workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=table-doctor), then connect your agent ([docs](https://www.cegtec.net/en/gtm-goat/docs/interfaces/connecting-agents/?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=table-doctor)).

Related: [`build-contact-table`](../build-contact-table/SKILL.md) builds a table the way this
skill expects it; [`organize-table`](../../skills/organize-table/SKILL.md) only changes the display.

## Composition

Modules used, in order (the how lives in the module; this play adds only its own order, gates and parameters):

1. [03-find-sources](../../modules/03-find-sources.md): source order is checked against this module
2. [04-qualify-companies](../../modules/04-qualify-companies.md): company gate
3. [05-find-and-link-contacts](../../modules/05-find-and-link-contacts.md): contact cascade
4. [06-qualify-and-enrich-contacts](../../modules/06-qualify-and-enrich-contacts.md): enrichment, validation, salutation
5. [07-copy-and-sequence](../../modules/07-copy-and-sequence.md): slots the copy reads
6. [08-enrollment](../../modules/08-enrollment.md): the enroll gate

## Purpose

Examine an **existing** table without changing it and give the human a list of findings with
concrete repairs. The diagnosis is no new logic: it is the acceptance check
(`workspace_table_preflight`, rules over the column graph) plus a look at past runs
(`workspace_table_run_health`). Repairs happen only after confirmation, because a repair
changes what future runs do, send and cost.

## Steps

1. **Read the graph.** `workspace_tables_list({ name: '<part of the name>' })` (without `name`
   only the first 50; `next_offset` pages) → find the table by name. Then
   `workspace_table_get({ table: "<id>", include: ["config"], limit: 3 })`. Name the stages in
   one sentence: source → enrichment → gate → action. If that fails, that is the first finding.
2. **Source order.** `workspace_table_list_sources({ table: "<id>" })` → `sources` and
   `inflows`. Rule: pool lookalike audience → pool contacts for the persona → live sources only
   as a fallback (LinkedIn, Maps, scraping actors: `scraping`, `lead_sourcing`, `linkedin_jobs`,
   `indeed_jobs`, `generic_actor`). Finding, if a live source runs without the table having been
   filled from the pool first, or if several live sources run in parallel without a reason.
   Proposal: put a lookalike source with `preview: true` in front, set the live source to
   `cadence: 'off'` and use it only for the proven gap.
3. **Acceptance.** `workspace_table_preflight({ table: "<id>", expect: ["enrolls_leads"] })`;
   `expect` is the goal from the parameter `goal`. Order findings by severity. Build traps the
   acceptance check knows as rules, among others:
   - `adressen_verklebt`: the send address is glued together from several addresses by a
     formula; a cell contains two `@`.
   - `anrede_ohne_formtor`: an AI salutation goes into the send, but enrollment gates only on
     `is_not_empty`; a prompt echo is not empty either.
   - `anrede_kleinstmodell`: the salutation runs on the smallest model tier, which writes the
     prompt back into the cell.
   - `versand_ohne_validierung`: enrollment without prior email validation.
   Plus the general rules: dead gates, a cascade without a start, empty placeholders, budget
   cut offs.
4. **Read the runs.** `workspace_table_run_health({ table: "<id>" })` per column: failed,
   skipped with reason, cut off by budget. Then
   `list_runs({ source: "table", table_id: "<id>", limit: 10 })`. A gate that blocks many rows
   often has its cause one stage further left; walk left until a column has real values.
5. **Proposal.** Present the findings: per finding rule, column, affected rows, cost of the
   repair, the exact call (for example
   `workspace_table_add_column({ table: "<id>", column: "salutation", config: { model: "<capable small model>" } })`),
   and whether existing cells must be recomputed. **Stop here** and wait for confirmation.
6. **Repair.** Carry out only the confirmed points: `workspace_table_add_column` WITH `column`
   (the column key; `config` is merged, `run_condition` replaced) changes an existing column;
   `workspace_table_add_column` WITHOUT `column` adds a new one (for example validation before
   enrollment); `workspace_table_update` (`column_order: "dependency"`) fixes order and groups.
   Then `workspace_table_preflight` with the same `expect` again: the finding must be gone and
   no new one may appear.

## Never

- Change anything in the table without an order or a stance that allows it; when in doubt,
  propose with a warning.
- Recompute cells (`workspace_table_run_column`) as part of the diagnosis; the diagnosis is
  read only. An ordered repair run uses the existing conversation or workspace budget or the
  default cap without asking again; only overruns need a new cost approval. Sending and
  enrollment stay subject to approval.
- Touch running sequences or enrollments; findings about them go to the human.
- Claim a finding that neither preflight nor run_health supports; suspicions are named as
  suspicions.
- Glue the send address together with a formula to "quickly" fix `adressen_verklebt`.

## Example

Human: "The table *Acme roofers north* hardly enrolls anyone."

1. `workspace_tables_list({ name: 'Acme roofers' })` → `Acme roofers north` (id `t_123`).
   `workspace_table_get({ table: "t_123", include: ["config"], limit: 3 })` →
   source → `email` (formula) → `salutation` (AI, smallest tier) → `enroll`
   (gate `salutation is_not_empty`).
2. `workspace_table_preflight({ table: "t_123", expect: ["enrolls_leads"] })` →
   `adressen_verklebt@email` (blocker), `anrede_kleinstmodell@salutation` (warning),
   `anrede_ohne_formtor@enroll` (warning), `versand_ohne_validierung@enroll` (warning).
3. `workspace_table_run_health({ table: "t_123" })` → `enroll`: many skipped "salutation
   empty"; `salutation`: even more skipped "email empty". The cause sits at `email`.
4. Proposal: (a) replace `email` with a contact resolution (person before company),
   (b) move the salutation to a capable model, (c) gate enrollment on the fixed opening of the
   formal salutation, (d) add a validation column before `enroll`. Costs from
   `workspace_table_preflight` with `max_credits`. The human confirms (b) and (c).
5. `workspace_table_add_column` for (b) and (c), then `workspace_table_preflight` again →
   `anrede_kleinstmodell` and `anrede_ohne_formtor` are gone; `adressen_verklebt` stays open and
   is reported again.

## Done when

- The list of findings with evidence (preflight rule or run_health number) is with the human.
- Every confirmed repair is done, and the second preflight no longer shows the finding, with
  no new one.
- Unconfirmed findings are named as open.
