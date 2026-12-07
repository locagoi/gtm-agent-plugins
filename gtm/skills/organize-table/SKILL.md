---
name: organize-table
description: Use when a workspace table has grown unreadable, with columns in no order, helper and raw JSON columns in the way, or one table mixing company and person columns. Sorts columns left to right in run order, groups them, hides helpers, saves a working view, and splits mixed tables into a company table and a contact table. Display only: never changes gates, runs or cell values. Part of the closed loop (see closed-loop); housekeeping between "find and enrich" and "enroll".
allowed-tools: Bash, Read, Grep, Glob
---

# Organize a table

Order is display only. This skill never changes gates, `auto_run`, prompts, cell values,
running jobs or credits. Anything that does goes through the normal preview and yes.

Obeys the rules in **`closed-loop`**: read the result back, never trust the write response.

## Tools (all free)

`workspace_table_get` (schema and views), `workspace_table_update` (`column_order`,
`column_groups`, `hidden_columns`, `name`, `folder`), `workspace_table_view_save` (a named
filtered view), `workspace_table_create` for a split. Read the exact `column_groups` format
from a table that already has groups; do not guess it.

## Steps

1. **Save a rollback first.** Read `column_order`, `column_groups`, `hidden_columns` and the
   views, and keep them in a file. Rollback means writing those values back.
2. **Is anything running?** Check the table's run health. Do not start or stop a run to tidy.
3. **Order columns left to right in run order:** identity, qualification (each gate sits right
   of its inputs), contact data, personalization, enrollment, status.
4. **Group** each block under a short numbered name so the order stays readable.
5. **Hide** helper, raw JSON, probe and retired columns. Never hide a column an active gate
   points at without saying so. Hidden is not off.
6. **Set `column_order` last.** Any later column edit reshuffles it. Read it back.
7. **Save a working view** named "Work": only rows that need something next. Read it back.
8. **Report in three lines:** table and link, visible columns before and after, rollback file.

## Splitting a mixed table

A table with company and person columns is cut wrong: a company-bound table cannot send.

```
Company table: source, company, domain, ICP, gates
  -> create_lead column (target table)    creates the lead and its row, free
     -> Contact table: person, address, validation, salutation
        -> enroll column (terminal, far right)
```

1. Check what the table is (`entity_binding`, row count, which columns are company or person).
   Do not rebuild a table that runs, gates or campaigns still point at.
2. Build the new tables and wire `create_lead`. Limit it to the first person per company.
3. Retire the old table only after the counts match through the real gate. Rename it and move
   it to an archive folder; never delete it without an explicit yes.

## Rules

- Do not rename a column whose key external wiring points at. Display names are free.
- Pre-send checks, suppression and spend limits stay as they are.
- A missing grouping or view feature is a gap to report with `report_issue`, not a workaround.
