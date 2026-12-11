---
name: recurring-source
description: "The user does not want a one off list but continuous new companies or leads (\"new fitting companies every day\"): a source that repeats."
source: "gtm-goat-plays/recurring_source"
source_hash: "3ad78f693f75"
---

# Supply that arrives by itself every day

Runs natively in GTM GOAT (`get_play recurring_source`); with any agent via the GTM GOAT MCP.
Start: [create a GTM GOAT workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=recurring_source), then connect your agent as the [repo README](../../../README.md) describes.

## When to use

The user does not want a one off list but continuous new companies or leads ("new fitting companies every day"): a source that repeats.

## KPI

- Main KPI: days with new gate passing rows.
- Efficiency KPI: credits per gate passing row.
- Expected range: EXPECTED_RANGE, set from your own baseline; no benchmark here.
- Minimum n: MIN_N scheduled runs before you judge.
- Stop criterion: stop or rework when the main KPI stays below STOP_THRESHOLD after MIN_N, or when the efficiency KPI exceeds MAX_COST.
- Evidence level: hypothesis.

## Composition

This play combines:

- [Module 3: discover and attach sources (maximum coverage)](../../modules/03-find-sources.md)
- Shared step: [Orient before creating anything](../../modules/_shared-steps.md#orient)
- Shared step: [Learn from what exists: templates and running tables first](../../modules/_shared-steps.md#learn)

The steps below are the ones only this play adds.

## Steps

1. **Attach the source once and check it once by hand.** First prove that the source delivers rows for THESE search parameters at all. A schedule on an unchecked source silently produces zero rows every day.

   Tools: `workspace_table_add_source`, `list_runs`

2. **Only then set the schedule.** The schedule turns the checked source into recurring supply. It replaces no cron and no workflow: the table fetches its own rows.

   Tools: `workspace_table_schedule_source`

3. **Switch on the cascade so new rows are processed at once.** Without auto_run freshly imported rows sit unprocessed. With the cascade the module columns run for every new row, which is why the cost cap is mandatory here.

   Tools: `workspace_table_add_column`, `workspace_table_run_column`

## Guardrails

- Recurring source plus cascade means recurring COST. max_credits is no formality here.
- A source that delivered zero rows once also delivers zero rows on a schedule. Check the number first, then schedule.
