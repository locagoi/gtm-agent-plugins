---
name: 01-knowledge-from-customer-data
description: "Before any playbook or table exists: derive ICP, persona, offer and proof from CRM wins, running outbound and existing lists."
source: "gtm-goat-plays/wissen_aus_kundendaten"
source_hash: "2b9f6359f0f4"
---

# Module 1: derive Wissen from real customer data

Runs natively in GTM GOAT (`get_play wissen_aus_kundendaten`); with any agent via the GTM GOAT MCP.
Start: [create a GTM GOAT workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=wissen_aus_kundendaten), then connect your agent as the [repo README](../../README.md) describes.

Module 1 of the [chain](README.md). Callable on its own.

## When to use

Before any playbook or table exists: derive ICP, persona, offer and proof from CRM wins, running outbound and existing lists.

## KPI

- Main KPI: share of ICP checks that agree with a human review.
- Efficiency KPI: hours from first data read to approved ICP asset.
- Expected range: EXPECTED_RANGE, set from your own baseline; no benchmark here.
- Minimum n: MIN_N won deals per ICP revision before you judge.
- Stop criterion: stop or rework when the main KPI stays below STOP_THRESHOLD after MIN_N, or when the efficiency KPI exceeds MAX_COST.
- Evidence level: hypothesis.

## Steps

1. **Orient before creating anything.** See [Orient before creating anything](_shared-steps.md#orient) in the shared steps.

2. **Learn from what exists: templates and running tables first.** See [Learn from what exists: templates and running tables first](_shared-steps.md#learn) in the shared steps.

3. **Read existing data instead of interviewing the user.** Won deals, existing leads and connected outbound tools say more precisely who buys than any self report. Wissen bundles this: an agent reads from the CRM (template) and creates ICP, persona and offer with wissen_asset_create; get_blueprint then shows the whole in sections.

   Tools: `list_leads`, `list_integrations`, `wissen_asset_create`, `get_blueprint`

4. **Measure the ICP, do not claim it.** get_icp_performance extracts the shared signature of the winners from real results. A claimed ICP cannot be falsified later; a measured one can. What is confirmed becomes a new ICP revision.

   Tools: `get_icp_performance`, `wissen_asset_create`

5. **Create assets with versions.** ICP, persona, offer, messaging angle and proof are stored as Wissen because every later stage (ICP check column, persona classification, copy) QUOTES them instead of duplicating them. When the asset changes, the whole chain changes.

   Tools: `wissen_asset_create`, `wissen_asset_list`

## Guardrails

- No invented ICP. Missing real data is a finding ("too little signal for X"), not an invitation to guess.
- Assets have versions: revise instead of overwrite, so it stays traceable which version carried which campaign.
