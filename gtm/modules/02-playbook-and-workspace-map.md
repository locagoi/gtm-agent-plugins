---
name: 02-playbook-and-workspace-map
description: "The Wissen stands; now the playbook (channels plus pinned Wissen) and its work surfaces are needed: company and contact table in ONE folder."
source: "gtm-goat-plays/playbook_und_mappe"
source_hash: "cd91593aa2f5"
---

# Module 2: create the playbook and build the folder (1:n tables)

Runs natively in GTM GOAT (`get_play playbook_und_mappe`); with any agent via the GTM GOAT MCP.
Start: [create a GTM GOAT workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=playbook_und_mappe), then connect your agent as the [repo README](../../README.md) describes.

Module 2 of the [chain](README.md). Callable on its own.

## When to use

The Wissen stands; now the playbook (channels plus pinned Wissen) and its work surfaces are needed: company and contact table in ONE folder.

## KPI

- Main KPI: share of tables bound to a playbook with pinned Wissen.
- Efficiency KPI: minutes from approved Wissen to bound tables.
- Expected range: EXPECTED_RANGE, set from your own baseline; no benchmark here.
- Minimum n: MIN_N tables created before you judge.
- Stop criterion: stop or rework when the main KPI stays below STOP_THRESHOLD after MIN_N, or when the efficiency KPI exceeds MAX_COST.
- Evidence level: hypothesis.

## Steps

1. **Ask the right questions, and only those.** See [Ask the right questions, and only those](_shared-steps.md#ask) in the shared steps.

2. **Learn from what exists: templates and running tables first.** See [Learn from what exists: templates and running tables first](_shared-steps.md#learn) in the shared steps.

3. **Challenge, do not just record.** See [Challenge, do not just record](_shared-steps.md#challenge) in the shared steps.

4. **Create the playbook and pin Wissen.** The playbook is the bracket: it carries the channels and the assets that checks and copy later quote. Without pinned Wissen every column has its own truth.

   Tools: `list_templates`, `create_playbook_from_template`, `workspace_object_create`, `playbook_asset_pin`, `get_playbook`

5. **Create tables in the SAME folder.** A folder (`folder`) groups tables: companies and contacts sit side by side and appear as tabs of the same folder. Several tables with the same folder value: that is the whole mechanism, there is no folder entity.

   Tools: `list_templates`, `workspace_table_from_template`, `workspace_table_create`, `workspace_tables_list`

6. **Bind the tables to the playbook.** Only the binding gives the rows playbook context (channels, Wissen, attribution). An unbound table is a list, not part of the motion.

   Tools: `playbook_table_link`, `playbook_tables_list`

## Guardrails

- entity_binding is decided at creation: company for the company table, lead for the contact table. Columns and enrollment depend on it later.
- A folder is created by the same `folder` value: no extra object, no extra call.
