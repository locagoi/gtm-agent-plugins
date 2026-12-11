---
name: 03-find-sources
description: "The tables stand; now the target group has to get in, from the sources THIS workspace actually has."
source: "gtm-goat-plays/quellen_entdecken"
source_hash: "f4e6192894d3"
---

# Module 3: discover and attach sources (maximum coverage)

Runs natively in GTM GOAT (`get_play quellen_entdecken`); with any agent via the GTM GOAT MCP.
Start: [create a GTM GOAT workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=quellen_entdecken), then connect your agent as the [repo README](../../README.md) describes.

Module 3 of the [chain](README.md). Callable on its own.

## When to use

The tables stand; now the target group has to get in, from the sources THIS workspace actually has.

## KPI

- Main KPI: rows delivered per source run that pass the ICP gate.
- Efficiency KPI: credits per gate passing row.
- Expected range: EXPECTED_RANGE, set from your own baseline; no benchmark here.
- Minimum n: MIN_N source runs before you judge.
- Stop criterion: stop or rework when the main KPI stays below STOP_THRESHOLD after MIN_N, or when the efficiency KPI exceeds MAX_COST.
- Evidence level: hypothesis.

## Steps

1. **Learn from what exists: templates and running tables first.** See [Learn from what exists: templates and running tables first](_shared-steps.md#learn) in the shared steps.

2. **Discover what is connected first.** Sources depend on the workspace: LinkedIn connection, scrapers, lead databases, own vendor integrations. A source that is not connected silently delivers nothing, which looks like "no hits".

   Tools: `workspace_capabilities`, `list_integrations`, `list_data_sources`

3. **Measured order, then combine.** Order follows the measured source ranking (find_companies plans by it; without a measurement, lookalike preview then pool); live sources only when the first ones deliver too little, with a named reason. Deduplication happens in the table, not in your head.

   Tools: `workspace_table_add_source`, `workspace_table_list_sources`

4. **Prove first, then schedule.** A schedule on an unchecked source produces zero rows every day. So run it once by hand, read the number, then set the cadence.

   Tools: `list_runs`, `workspace_table_schedule_source`

## Guardrails

- Paid source means max_credits, always.
- No guessing module ids: workspace_capabilities names the available ones.
