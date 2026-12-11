---
name: crm-as-source
description: "The user wants meetings from what already sits in the CRM: lost deals, former customers, never contacted accounts. No new sourcing; the rows are already there."
source: "gtm-goat-plays/crm_bestandsakquise"
source_hash: "3833a22970a2"
---

# CRM as SOURCE: reactivate the base instead of sourcing new

Runs natively in GTM GOAT (`get_play crm_bestandsakquise`); with any agent via the GTM GOAT MCP.
Start: [create a GTM GOAT workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=crm_bestandsakquise), then connect your agent as the [repo README](../../../README.md) describes.

## When to use

The user wants meetings from what already sits in the CRM: lost deals, former customers, never contacted accounts. No new sourcing; the rows are already there.

## KPI

- Main KPI: meetings from reactivated accounts.
- Efficiency KPI: messages per positive reply.
- Expected range: EXPECTED_RANGE, set from your own baseline; no benchmark here.
- Minimum n: MIN_N contacted accounts before you judge.
- Stop criterion: stop or rework when the main KPI stays below STOP_THRESHOLD after MIN_N, or when the efficiency KPI exceeds MAX_COST.
- Evidence level: hypothesis.

## Composition

This play combines:

- [Module 1: derive Wissen from real customer data](../../modules/01-knowledge-from-customer-data.md)
- [Module 7: copy per channel from Wissen, with angles to test](../../modules/07-copy-and-sequence.md)
- [Module 8: bind the sequence and enroll leads](../../modules/08-enrollment.md)
- Shared step: [Orient before creating anything](../../modules/_shared-steps.md#orient)
- Shared step: [Ask the right questions, and only those](../../modules/_shared-steps.md#ask)
- Shared step: [Learn from what exists: templates and running tables first](../../modules/_shared-steps.md#learn)
- Shared step: [Build columns left to right: gate first, sample of SAMPLE_ROWS, then roll out](../../modules/_shared-steps.md#build-columns)

The steps below are the ones only this play adds.

## Steps

1. **Bring the base in as a table, from the built in template.** The template "crm-bestandsakquise" already carries the right order: first classify WHAT the company is to us, then prove the reason, only then research. Built by hand this order almost always ends up the wrong way round.

   Tools: `list_templates`, `workspace_table_from_template`, `workspace_table_import_records`

2. **Classify the relationship before anything costs.** A former customer is not a cold contact: the classification (lost deal, former customer, never contacted) decides the tone AND whether the row moves on at all. It is cheap and runs without research.

   Tools: `workspace_table_add_column`, `workspace_table_run_column`

3. **Reach out only with a proven reason.** "Just checking in" is why reactivation usually fails. The "why now" column may explicitly output "no reason"; such rows stay put instead of costing reputation.

   Tools: `workspace_table_add_column`, `workspace_table_run_health`, `create_sequence`

## Guardrails

- Existing contacts have history: classify the relationship first, then write. A cold outreach text to a former customer is reputation damage, not a failed attempt.
- Rows without a proven reason are NOT contacted; "no reason" is a valid result of the chain.
- Every paid run needs max_credits and a dry run before it; test about SAMPLE_ROWS rows first.

## Related

- [CRM mining for the ICP](../../skills/plays/crm-mining.md)
- [Lost deal reactivation](../../skills/plays/lost-deal-reactivation.md)
