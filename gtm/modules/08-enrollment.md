---
name: 08-enrollment
description: "Copy and sequence stand; now sending begins: deliberate, gated, traceable."
source: "gtm-goat-plays/enrollment"
source_hash: "f4bd1334f1d9"
---

# Module 8: bind the sequence and enroll leads

Runs natively in GTM GOAT (`get_play enrollment`); with any agent via the GTM GOAT MCP.
Start: [create a GTM GOAT workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=enrollment), then connect your agent as the [repo README](../../README.md) describes.

Module 8 of the [chain](README.md). Callable on its own.

## When to use

Copy and sequence stand; now sending begins: deliberate, gated, traceable.

## KPI

- Main KPI: share of enrolled leads that receive step 1 without error.
- Efficiency KPI: enrollment errors per batch.
- Expected range: EXPECTED_RANGE, set from your own baseline; no benchmark here.
- Minimum n: MIN_N enrolled leads before you judge.
- Stop criterion: stop or rework when the main KPI stays below STOP_THRESHOLD after MIN_N, or when the efficiency KPI exceeds MAX_COST.
- Evidence level: hypothesis.

## Steps

1. **Create the terminal enroll column.** Enrollment belongs to the table because that is where the row sits with its copy and its gates. The column is terminal: it reads, it creates nothing further.

   Tools: `workspace_table_add_column`, `get_sequence`

2. **Start small, read the result.** Enroll a small batch first and check the events. Enrolling a very large batch at once reveals a configuration error only through the sender reputation.

   Tools: `workspace_table_run_column`, `get_campaign_stats`, `list_runs`

## Guardrails

- The enroll column run is a table run like any other: set max_credits, dry check first.
- The contactability check decides fail closed: opt out, blacklist or missing reachability means skipped, not sent.
- Daily limits per mailbox apply EXACTLY as configured. More volume comes from more senders, not from turning the sequence.
