---
name: design-a-table
description: "Whenever a table is created or grows by more than one column. Not a goal in itself but the shape every other table play is built in."
source: "gtm-goat-plays/tabelle_entwerfen"
source_hash: "9dd514d9c301"
---

# Design a table: left to right, in stages

Runs natively in GTM GOAT (`get_play tabelle_entwerfen`); with any agent via the GTM GOAT MCP.
Start: [create a GTM GOAT workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=tabelle_entwerfen), then connect your agent as the [repo README](../../../README.md) describes.

## When to use

Whenever a table is created or grows by more than one column. Not a goal in itself but the shape every other table play is built in.

## KPI

- Main KPI: share of columns whose gate can open (no dead gates in preflight).
- Efficiency KPI: paid cells spent before the first clean sample.
- Expected range: EXPECTED_RANGE, set from your own baseline; no benchmark here.
- Minimum n: MIN_N columns built before you judge.
- Stop criterion: stop or rework when the main KPI stays below STOP_THRESHOLD after MIN_N, or when the efficiency KPI exceeds MAX_COST.
- Evidence level: hypothesis.

## Composition

This play combines:

- [Module 4: check companies against the ICP (and signals)](../../modules/04-qualify-companies.md)
- [Module 6: classify the persona, then enrich and validate the email](../../modules/06-qualify-and-enrich-contacts.md)
- Shared step: [Orient before creating anything](../../modules/_shared-steps.md#orient)

The steps below are the ones only this play adds.

## Steps

1. **Name the stages BEFORE the first column exists.** A table is a process, not a form. The usual order is source data, then enrichment and research, then the decision (the gate), then the action (create lead, CRM, enroll). If you look for the stages afterwards, you build columns that point at neighbours that do not exist yet.

   Tools: `workspace_schema_get`, `workspace_capabilities`

2. **Create columns from LEFT to RIGHT.** A column reads what stands to its LEFT, through `{{cell.<key>}}` and through its gate (`run_condition`). A gate on a column that only runs later can NEVER open: its cells then carry the same message as a normally closed gate, and nobody sees the difference. Whole batches of qualified rows can silently go nowhere this way.

   Tools: `workspace_table_add_column`, `workspace_table_preflight`

3. **Fix the stages as groups.** `column_groups` turns a long row of columns into a few named stages, collapsible, with a heading that tells the human what happens there. `column_order` sets the reading direction; `dependency` derives it from the dependencies when the table grew instead of being planned. Both are display only and change no cell. Leaving them out costs nothing except clarity.

   Tools: `workspace_table_update`

4. **Dry check before money flows.** The preflight names dead gates, the cost of a full pass and the resolved example inputs: exactly the errors that otherwise only show up during the run.

   Tools: `workspace_table_preflight`, `workspace_table_run_column`

## Guardrails

- A paid run needs max_credits. The dry run before it costs nothing and shows the same numbers.
- A gate may only point at columns LEFT of its own. Otherwise it never opens, and that looks like "skipped".
- Groups are display, not execution: they change neither the order nor the dependencies of the run.
- Name the stages first, then create columns. Ordering a grown table afterwards costs more than planning it.
