---
name: crm-as-destination
description: "The user wants findings and enrichment to land in the CRM: \"create the qualified companies as accounts\", \"write the reply to the contact\", \"create a deal on interest\"."
source: "gtm-goat-plays/crm_als_ziel"
source_hash: "866f0c5e3d7b"
---

# CRM as DESTINATION: write results back without duplicates

Runs natively in GTM GOAT (`get_play crm_als_ziel`); with any agent via the GTM GOAT MCP.
Start: [create a GTM GOAT workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=crm_als_ziel), then connect your agent as the [repo README](../../../README.md) describes.

## When to use

The user wants findings and enrichment to land in the CRM: "create the qualified companies as accounts", "write the reply to the contact", "create a deal on interest".

## KPI

- Main KPI: records written without duplicates.
- Efficiency KPI: duplicates per run.
- Expected range: EXPECTED_RANGE, set from your own baseline; no benchmark here.
- Minimum n: MIN_N written records before you judge.
- Stop criterion: stop or rework when the main KPI stays below STOP_THRESHOLD after MIN_N, or when the efficiency KPI exceeds MAX_COST.
- Evidence level: hypothesis.

## Composition

This play combines:

- [Module 8: bind the sequence and enroll leads](../../modules/08-enrollment.md)
- Shared step: [Orient before creating anything](../../modules/_shared-steps.md#orient)

The steps below are the ones only this play adds.

## Steps

1. **Check HOW the CRM is connected.** The CRM is a vendor like any other: either a connected integration with a credential reference, or not at all. Without a connection every write attempt is a delayed failure.

   Tools: `list_integrations`, `workspace_capabilities`, `connect_integration`

2. **Write as a terminal column, not as a side effect.** A tool column of category CRM writes per row and records provenance and cost. It is terminal: it reads the row and writes outside, it creates no further columns.

   Tools: `workspace_table_add_column`, `workspace_table_run_column`

3. **Settle duplicate protection BEFORE the first write.** A second run must not create a second account. Which key decides (domain, email, external id) belongs in the column configuration, not in the hope that it works out.

   Tools: `workspace_table_add_column`, `workspace_table_run_health`, `list_runs`

## Guardrails

- Writing to the CRM is an action outside: first dry_run or a small batch with max_credits, then the whole column.
- The duplicate key is decided BEFORE the first run. A second run without a key doubles the customer's records.
- Writing categories NEVER bypass the send brakes: opt out and blacklist apply even when the CRM is the destination.

## Related

- [CRM blacklist reconciliation](../../skills/plays/crm-blacklist-sync.md)
