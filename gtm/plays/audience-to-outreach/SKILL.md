---
name: audience-to-outreach
description: "The user wants to win new leads, qualify them and reach out, for example \"find fitting companies, check them and build me a LinkedIn sequence\". This is the default path of the product."
source: "gtm-goat-plays/lead_list_to_outreach"
source_hash: "c65895a8d094"
---

# From target group to running outreach

Runs natively in GTM GOAT (`get_play lead_list_to_outreach`); with any agent via the GTM GOAT MCP.
Start: [create a GTM GOAT workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=lead_list_to_outreach), then connect your agent as the [repo README](../../../README.md) describes.

## When to use

The user wants to win new leads, qualify them and reach out, for example "find fitting companies, check them and build me a LinkedIn sequence". This is the default path of the product.

## KPI

- Main KPI: positive replies from the new audience.
- Efficiency KPI: cost per positive reply.
- Expected range: EXPECTED_RANGE, set from your own baseline; no benchmark here.
- Minimum n: MIN_N sends before you judge.
- Stop criterion: stop or rework when the main KPI stays below STOP_THRESHOLD after MIN_N, or when the efficiency KPI exceeds MAX_COST.
- Evidence level: hypothesis.

## Composition

This play combines:

- [Module 3: discover and attach sources (maximum coverage)](../../modules/03-find-sources.md)
- [Module 4: check companies against the ICP (and signals)](../../modules/04-qualify-companies.md)
- [Module 6: classify the persona, then enrich and validate the email](../../modules/06-qualify-and-enrich-contacts.md)
- [Module 7: copy per channel from Wissen, with angles to test](../../modules/07-copy-and-sequence.md)
- [Module 8: bind the sequence and enroll leads](../../modules/08-enrollment.md)
- Shared step: [Orient before creating anything](../../modules/_shared-steps.md#orient)
- Shared step: [Learn from what exists: templates and running tables first](../../modules/_shared-steps.md#learn)

The steps below are the ones only this play adds.

## Steps

1. **Create the table: it is the workspace, not an intermediate step.** The table carries data AND processing. entity_binding decides what a row IS (company for company lists, lead for people). It cannot be changed freely later because columns and enrollment depend on it.

   Tools: `workspace_table_create`

2. **Get rows: attach a source instead of filling by hand.** A source fills the table repeatably and with provenance. Creating rows one by one loses exactly the traceability the table exists for. Existing list? Then import instead of source.

   Tools: `workspace_table_add_source`, `workspace_table_import_records`

3. **Create module columns in processing order.** Every column is a typed action per row, and they run in the order in which they read from each other: qualify first (cheap, filters out), then enrich (expensive, only for survivors), then write. Enriching before qualifying pays for rows that drop out right after.

   Tools: `workspace_table_add_column`

4. **Dry check, then run paid.** The dry run shows scope and cost without paying. Only then the live run with a cap: without max_credits a paid module does not start. ONE call over the whole column, not many over a few rows each: every call becomes its own job, and one job works its cells in parallel. Called in small pieces, hundreds of jobs slow each other down.

   Tools: `workspace_table_cascade_preview`, `workspace_table_run_column`, `list_runs`

5. **Create the sequence: the touch plan the lead experiences.** Only now, because the sequence needs the finished texts or a template with {{slots}}. Creating sends nothing; sending starts only through enrollment.

   Tools: `create_sequence`

6. **Enroll: the one deliberate handover into sending.** The default path is the terminal enroll column of the table (all three channels). Direct enrollment is the exception for single leads. Both pass the same contactability check.

   Tools: `workspace_table_add_column`, `enroll_linkedin_sequence`

## Guardrails

- A paid run ALWAYS needs max_credits; without a cap it does not start. Check with dry_run first (no charge).
- Sending is gated: the contactability check decides fail closed; a rejected row is skipped instead of sent.
- No automatic retries. A failed run is read, not blindly restarted.
