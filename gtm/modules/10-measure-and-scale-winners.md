---
name: 10-measure-and-scale-winners
description: "It is running and replies come in. Now the chain closes: what pulls, why, and more of what."
source: "gtm-goat-plays/gewinner_skalieren"
source_hash: "642a3474b435"
---

# Module 10: measure, understand, scale the winner

Runs natively in GTM GOAT (`get_play gewinner_skalieren`); with any agent via the GTM GOAT MCP.
Start: [create a GTM GOAT workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=gewinner_skalieren), then connect your agent as the [repo README](../../README.md) describes.

Module 10 of the [chain](README.md). Callable on its own.

## When to use

It is running and replies come in. Now the chain closes: what pulls, why, and more of what.

## KPI

- Main KPI: positive replies per week from the scaled signature.
- Efficiency KPI: cost per positive reply.
- Expected range: EXPECTED_RANGE, set from your own baseline; no benchmark here.
- Minimum n: MIN_N positive replies before you judge.
- Stop criterion: stop or rework when the main KPI stays below STOP_THRESHOLD after MIN_N, or when the efficiency KPI exceeds MAX_COST.
- Evidence level: hypothesis.

## Steps

1. **Read replies, do not just count them.** The number says THAT, the reply says WHY. Objections and agreements are the material the next angle is made of.

   Tools: `list_recent_replies`, `get_campaign_stats`

2. **Ask back along the chain.** A positive reply only becomes knowledge once it is assigned to a source, a persona and an angle. Otherwise you scale chance.

   Tools: `get_funnel`, `get_icp_performance`

3. **Source the same signature again.** Scaling means repeating the recognised cause: fetch companies similar to the winners, run the same angle, switch off the rest.

   Tools: `workspace_table_add_source`, `workspace_table_schedule_source`

## Guardrails

- No scaling without an assigned cause: more volume on an ununderstood result multiplies the error.
- Winning patterns go back into Wissen (asset revision); otherwise only the human learns, not the system.
