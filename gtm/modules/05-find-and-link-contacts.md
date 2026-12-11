---
name: 05-find-and-link-contacts
description: "Companies are qualified; now people are needed, in a second table of the same folder, connected to the company row."
source: "gtm-goat-plays/kontakte_finden_und_verknuepfen"
source_hash: "7c4be45e40ab"
---

# Module 5: find contacts and bind them to the company

Runs natively in GTM GOAT (`get_play kontakte_finden_und_verknuepfen`); with any agent via the GTM GOAT MCP.
Start: [create a GTM GOAT workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=kontakte_finden_und_verknuepfen), then connect your agent as the [repo README](../../README.md) describes.

Module 5 of the [chain](README.md). Callable on its own.

## When to use

Companies are qualified; now people are needed, in a second table of the same folder, connected to the company row.

## KPI

- Main KPI: qualified companies with at least one contact of the target persona.
- Efficiency KPI: credits per bound contact.
- Expected range: EXPECTED_RANGE, set from your own baseline; no benchmark here.
- Minimum n: MIN_N qualified companies before you judge.
- Stop criterion: stop or rework when the main KPI stays below STOP_THRESHOLD after MIN_N, or when the efficiency KPI exceeds MAX_COST.
- Evidence level: hypothesis.

## Steps

1. **Create the contact table in the same workbook.** People are rows of their own (entity_binding lead). The same `folder` keeps them next to the company table; the interface shows both as sheets.

   Tools: `list_templates`, `workspace_table_from_template`, `workspace_table_create`

2. **Search contacts ONLY for qualified companies.** Cheapest first: imprint contact (managing director name), then the pool (verified address), live only as fallback. The search runs as a column on the COMPANY table with the ICP verdict as gate: what fails creates no contacts.

   Tools: `workspace_table_add_column`, `find_leads_at_company`

3. **Bind every contact to its company.** The relation column is the connection: through it the contact inherits playbook context and attribution, and evaluations can trace reply to contact to company to source. Without the binding it is a loose list of names.

   Tools: `workspace_table_add_column`, `workspace_table_get`

## Guardrails

- A contact row without company binding is a defect, not a special case: it drops out of every evaluation.
- Contact sources also depend on the workspace (LinkedIn, research agent, vendor): discover first, then choose.
