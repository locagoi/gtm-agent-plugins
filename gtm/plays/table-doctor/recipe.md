---
name: table-doctor-recipe
description: "A table delivers less than expected, cells stay empty or \"skipped\", a chain does not run by itself, or a foreign table should be checked before enrollment. Reads first, then proposes."
source: "gtm-goat-plays/tabellen_doktor"
source_hash: "02c39849148b"
---

# Table doctor: examine an existing table and propose repairs

Runs natively in GTM GOAT (`get_play tabellen_doktor`); with any agent via the GTM GOAT MCP.
Start: [create a GTM GOAT workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=tabellen_doktor), then connect your agent as the [repo README](../../../README.md) describes.

## When to use

A table delivers less than expected, cells stay empty or "skipped", a chain does not run by itself, or a foreign table should be checked before enrollment. Reads first, then proposes.

## KPI

- Main KPI: preflight blockers fixed per examined table.
- Efficiency KPI: credits recovered from skipped or failed cells.
- Expected range: EXPECTED_RANGE, set from your own baseline; no benchmark here.
- Minimum n: MIN_N examined tables before you judge.
- Stop criterion: stop or rework when the main KPI stays below STOP_THRESHOLD after MIN_N, or when the efficiency KPI exceeds MAX_COST.
- Evidence level: hypothesis.

## Composition

This play combines:

- [Module 4: check companies against the ICP (and signals)](../../modules/04-qualify-companies.md)
- [Module 6: classify the persona, then enrich and validate the email](../../modules/06-qualify-and-enrich-contacts.md)
- [Module 8: bind the sequence and enroll leads](../../modules/08-enrollment.md)

The steps below are the ones only this play adds.

## Steps

1. **Read the graph: columns, gates, configuration.** First see what is built: which column reads what, which gate hangs on what, which model, which category. Without config, glued formulas and model choice stay invisible.

   Tools: `workspace_tables_list`, `workspace_table_get`

   Check before the next step: workspace_table_get with include ['config'] and a few rows: the stages of the table can be named in one sentence (source, gate, ..., action). If that fails, THAT is the first finding.

2. **Run the acceptance check with the goal the table should meet.** The preflight knows the build traps as rules: glued addresses, AI salutation without format gate, sending without validation, dead gates, cascade without start, budget cut offs, empty placeholders. With a declared goal (for example expect ['enrolls_leads', 'runs_daily']) it also names what is missing.

   Tools: `workspace_table_preflight`

   Check before the next step: Note every finding with its severity; 'blocker' first. A finding without a matching rule stays a guess and is named as such.

3. **Read past runs: what was REALLY lost, and why.** The preflight describes the configuration, run_health the reality: per column failed, skipped with reason, cut off at the budget. A gate that blocks many rows with "salutation empty" often has its cause one stage further left (no address).

   Tools: `workspace_table_run_health`, `list_runs`

   Check before the next step: For every column with many skipped or failed cells, follow the cause one stage to the left until you reach a column with real values.

4. **Present finding and repair proposal; repair only after confirmation.** A repair changes what future runs do and cost. The proposal names per finding: what is, what it costs (rows, credits), which call fixes it, and whether existing cells must be recalculated.

   Tools: `workspace_table_update`, `workspace_table_add_column`, `workspace_table_preflight`

   Check before the next step: After every confirmed repair run the preflight again: the fixed finding is gone, and no new one appeared.

## Guardrails

- The doctor proposes; changes happen only after the human confirms. A repair changes cost and sending of future runs.
- Recalculating is a paid run like any other: max_credits, sample first.
- Running sequences with active leads are not touched; the finding goes to the human.
