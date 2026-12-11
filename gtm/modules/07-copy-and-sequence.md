---
name: 07-copy-and-sequence
description: "Qualified, reachable contacts stand; now texts and the touch plan are created."
source: "gtm-goat-plays/copy_und_sequenz"
source_hash: "a59ff396c5dd"
---

# Module 7: copy per channel from Wissen, with angles to test

Runs natively in GTM GOAT (`get_play copy_und_sequenz`); with any agent via the GTM GOAT MCP.
Start: [create a GTM GOAT workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=copy_und_sequenz), then connect your agent as the [repo README](../../README.md) describes.

Module 7 of the [chain](README.md). Callable on its own.

## When to use

Qualified, reachable contacts stand; now texts and the touch plan are created.

## KPI

- Main KPI: positive reply rate per angle.
- Efficiency KPI: messages per positive reply.
- Expected range: EXPECTED_RANGE, set from your own baseline; no benchmark here.
- Minimum n: MIN_N sends per angle before you judge.
- Stop criterion: stop or rework when the main KPI stays below STOP_THRESHOLD after MIN_N, or when the efficiency KPI exceeds MAX_COST.
- Evidence level: hypothesis.

## Steps

1. **Challenge, do not just record.** See [Challenge, do not just record](_shared-steps.md#challenge) in the shared steps.

2. **Build columns left to right: gate first, sample of SAMPLE_ROWS, then roll out.** See [Build columns left to right: gate first, sample of SAMPLE_ROWS, then roll out](_shared-steps.md#build-columns) in the shared steps.

3. **Read the playbook channels.** Which channels are played is written in the playbook, not in the agent's gut feeling. Every configured channel needs its own copy.

   Tools: `get_playbook`, `wissen_asset_list`

4. **AI columns fill the {{slots}}.** Personalisation is created per row in columns (hook, opener, subject) that quote cells and Wissen. The sequence holds the structure, the columns the content.

   Tools: `workspace_table_add_column`, `workspace_table_run_column`

5. **Create several angles and preview them.** An angle is a hypothesis; two or three make it measurable later which one pulls. The preview shows the FINISHED text for a real lead, including the brake that might park it.

   Tools: `create_sequence`, `preview_sequence_for_lead`

## Guardrails

- Copy columns are AI runs: set max_credits and dry check first. Several angles mean multiple cost per row.
- Slots from table values are written {{cell.<column>}}; other spellings stay empty, and empty means an unpersonalised mass mail.
- Creating sends nothing. Even a finished sequence stays still until enrollment.
- Every variant needs a named hypothesis; otherwise a second angle is just more volume you cannot evaluate later.
