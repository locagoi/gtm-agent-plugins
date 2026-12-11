---
name: enrich-existing-list
description: "The user already has companies or contacts (CSV, export, old list) and wants them filled and scored without new sourcing."
source: "gtm-goat-plays/enrich_existing_list"
source_hash: "1466f8a10605"
---

# Enrich an existing list

Runs natively in GTM GOAT (`get_play enrich_existing_list`); with any agent via the GTM GOAT MCP.
Start: [create a GTM GOAT workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=enrich_existing_list), then connect your agent as the [repo README](../../../README.md) describes.

## When to use

The user already has companies or contacts (CSV, export, old list) and wants them filled and scored without new sourcing.

## KPI

- Main KPI: share of imported rows enriched with a valid address.
- Efficiency KPI: credits per enriched row.
- Expected range: EXPECTED_RANGE, set from your own baseline; no benchmark here.
- Minimum n: MIN_N imported rows before you judge.
- Stop criterion: stop or rework when the main KPI stays below STOP_THRESHOLD after MIN_N, or when the efficiency KPI exceeds MAX_COST.
- Evidence level: hypothesis.

## Composition

This play combines:

- [Module 6: classify the persona, then enrich and validate the email](../../modules/06-qualify-and-enrich-contacts.md)
- Shared step: [Orient before creating anything](../../modules/_shared-steps.md#orient)
- Shared step: [Learn from what exists: templates and running tables first](../../modules/_shared-steps.md#learn)

The steps below are the ones only this play adds.

## Steps

1. **Import instead of sourcing.** The rows already exist. A source would fetch new, different companies: not the task, and extra cost.

   Tools: `workspace_table_create`, `workspace_table_import_records`

2. **Put enrichment columns on the imported rows.** The columns read from the imported fields. So the import must come BEFORE the column build; otherwise there is no input for the column to point at.

   Tools: `workspace_table_add_column`

3. **Dry check, then run with a cap.** Imported lists are often large and costs jump accordingly. The dry run shows both beforehand.

   Tools: `workspace_table_cascade_preview`, `workspace_table_run_column`, `list_runs`

## Guardrails

- Paid enrichment needs max_credits; with imported lists the row count drives the cost.
- Remove duplicate rows before enriching: every duplicate is paid twice otherwise.
