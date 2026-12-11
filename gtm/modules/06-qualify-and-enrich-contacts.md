---
name: 06-qualify-and-enrich-contacts
description: "Contacts are in the table; before copy or sending, role and reachability must be right."
source: "gtm-goat-plays/kontakte_qualifizieren_anreichern"
source_hash: "794f260d9107"
---

# Module 6: classify the persona, then enrich and validate the email

Runs natively in GTM GOAT (`get_play kontakte_qualifizieren_anreichern`); with any agent via the GTM GOAT MCP.
Start: [create a GTM GOAT workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=kontakte_qualifizieren_anreichern), then connect your agent as the [repo README](../../README.md) describes.

Module 6 of the [chain](README.md). Callable on its own.

## When to use

Contacts are in the table; before copy or sending, role and reachability must be right.

## KPI

- Main KPI: share of persona fit contacts with a valid address.
- Efficiency KPI: credits per valid address.
- Expected range: EXPECTED_RANGE, set from your own baseline; no benchmark here.
- Minimum n: MIN_N persona fit contacts before you judge.
- Stop criterion: stop or rework when the main KPI stays below STOP_THRESHOLD after MIN_N, or when the efficiency KPI exceeds MAX_COST.
- Evidence level: hypothesis.

## Steps

1. **Build columns left to right: gate first, sample of SAMPLE_ROWS, then roll out.** See [Build columns left to right: gate first, sample of SAMPLE_ROWS, then roll out](_shared-steps.md#build-columns) in the shared steps.

2. **Classify the persona without research.** Classification against the persona asset is a cheap sorting of what EXISTS (title, company), not a web research. Letting it research pays research for contacts that drop out right after.

   Tools: `wissen_asset_get`, `workspace_table_add_column`

3. **Email in a waterfall, then validate.** First the waterfall (first hit wins, vendors by coverage), then validation. An unvalidated address later costs deliverability, more expensive than any check.

   Tools: `workspace_table_add_column`, `enrich_contact`, `validate_email`

4. **Pass on survivors only.** The gates sit in run_condition: no fitting persona, no enrichment; no valid email, no copy, no enrollment.

   Tools: `workspace_table_add_column`, `workspace_table_run_column`, `workspace_table_run_health`

## Guardrails

- Order is money: classify (cheap) before enrich (expensive) before write (expensive). Every paid run needs max_credits and a dry run before it.
- Validation is not optional when sending by email.
