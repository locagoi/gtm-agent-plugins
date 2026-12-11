---
name: 04-qualify-companies
description: "The company table has rows; before anything expensive happens the ICP check decides who moves on at all."
source: "gtm-goat-plays/firmen_qualifizieren"
source_hash: "b9c65ad1dc4d"
---

# Module 4: check companies against the ICP (and signals)

Runs natively in GTM GOAT (`get_play firmen_qualifizieren`); with any agent via the GTM GOAT MCP.
Start: [create a GTM GOAT workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=firmen_qualifizieren), then connect your agent as the [repo README](../../README.md) describes.

Module 4 of the [chain](README.md). Callable on its own.

## When to use

The company table has rows; before anything expensive happens the ICP check decides who moves on at all.

## KPI

- Main KPI: share of gate verdicts confirmed by a human sample.
- Efficiency KPI: credits per qualified company.
- Expected range: EXPECTED_RANGE, set from your own baseline; no benchmark here.
- Minimum n: MIN_N companies checked before you judge.
- Stop criterion: stop or rework when the main KPI stays below STOP_THRESHOLD after MIN_N, or when the efficiency KPI exceeds MAX_COST.
- Evidence level: hypothesis.

## Steps

1. **Build columns left to right: gate first, sample of SAMPLE_ROWS, then roll out.** See [Build columns left to right: gate first, sample of SAMPLE_ROWS, then roll out](_shared-steps.md#build-columns) in the shared steps.

2. **ICP check as a research agent column (company_research with output_schema) that QUOTES the asset.** Default for ICP and fit checks is the research agent column: enrichment, category company_research, args_template { name, domain, instructions } and an output_schema with fits (boolean), reason (string) and source (URL): a low per row cost and a verdict with evidence. The rule sits in the instructions and comes from the pinned ICP asset, not from a copied version. Without evidence fits=false and the reason says so. A cheaper decision column only on explicit choice: it gives no reason and on thin input answers "too uncertain" for a large share of rows.

   Tools: `wissen_asset_get`, `workspace_table_add_column`

3. **Prefilter cheaply, then check: pool data and imprint before research.** Columns without credit cost (pool company data, formulas) first and in front as a prefilter via run_condition: rows without domain or without fitting industry never reach the paid research column. Rows with fits=false do not continue; rows without evidence show "no reason found", never a raw error. Whoever explicitly chose the cheaper decision column sets min_confidence and on_error: { run_column: '<research_key>' } (only through workspace_table_add_column; when created through workspace_table_create, on_error is lost).

   Tools: `workspace_table_add_column`, `workspace_table_preflight`

4. **Optional signal columns, but only after the gate.** Signals (hiring, posts, website changes) sharpen prioritisation but cost. They only run for companies that passed the ICP check (run_condition).

   Tools: `workspace_table_add_column`

5. **Dry check, then run paid.** The cascade preview shows how many cells and which costs arise. Without a cap no paid run starts.

   Tools: `workspace_table_cascade_preview`, `workspace_table_run_column`, `workspace_table_run_health`

## Guardrails

- Every paid run needs max_credits and a prior dry run. The ICP check runs as a research agent column: preflight and a sample of SAMPLE_ROWS first, then the rest. The cheaper decision column only on explicit choice.
- The gate is a run_condition on whole CELLS; it cannot read subfields of a JSON value.
- A run with many "skipped" is no error but a working gate. run_health names the reason.
- First about SAMPLE_ROWS rows (row_ids), then the column, then automation. A bad prompt otherwise costs once per row.
