---
name: crm-as-trigger
description: "The user wants something to happen as soon as a record appears in the CRM: \"enrich every new account\", \"qualify new leads automatically\"."
source: "gtm-goat-plays/crm_trigger"
source_hash: "9ac47b83ee9c"
---

# CRM as TRIGGER: enrich new records automatically

Runs natively in GTM GOAT (`get_play crm_trigger`); with any agent via the GTM GOAT MCP.
Start: [create a GTM GOAT workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=crm_trigger), then connect your agent as the [repo README](../../../README.md) describes.

## When to use

The user wants something to happen as soon as a record appears in the CRM: "enrich every new account", "qualify new leads automatically".

## KPI

- Main KPI: new records enriched within the agreed time.
- Efficiency KPI: failed runs per new record.
- Expected range: EXPECTED_RANGE, set from your own baseline; no benchmark here.
- Minimum n: MIN_N new records before you judge.
- Stop criterion: stop or rework when the main KPI stays below STOP_THRESHOLD after MIN_N, or when the efficiency KPI exceeds MAX_COST.
- Evidence level: hypothesis.

## Composition

This play combines:

- [Module 9: reply handling and event workflows](../../modules/09-reply-handling.md)
- Shared step: [Orient before creating anything](../../modules/_shared-steps.md#orient)
- Shared step: [Learn from what exists: templates and running tables first](../../modules/_shared-steps.md#learn)

The steps below are the ones only this play adds.

## Steps

1. **Check the ready workflow template first.** For exactly this motion there is "crm-auto-enrich" as an installable template: a scanner for new records plus an enrichment step. A self built workflow does the same worse and without the tested step conditions.

   Tools: `list_templates`, `install_workflow_template`, `get_workflow_history`

2. **Dry run before the trigger goes live.** An event workflow fires without a human afterwards. dry_run shows would_call per step; whatever is wrong here later happens for every new record.

   Tools: `run_workflow`, `diagnose_workflow_run`

3. **Only then activate and watch.** Active means: it runs at night too. The first runs are read, not assumed; a silent failure per record adds up unnoticed.

   Tools: `set_workflow_enabled`, `list_runs`, `get_workflow_history`

## Guardrails

- A trigger without a read test run is a bet at the customer's expense: dry_run first.
- Enrichment per new record means running costs: set a cap and watch the runs.
- No automatic retries: a failed run is diagnosed, not blindly fired again.
