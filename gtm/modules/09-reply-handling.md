---
name: 09-reply-handling
description: "The user describes a trigger instead of a set: \"when a meeting is booked...\", \"when someone replies...\", \"when a signal comes in, then...\". That is a workflow, not a table and not a sequence."
source: "gtm-goat-plays/event_to_action"
source_hash: "6908d5b60892"
---

# Module 9: reply handling and event workflows

Runs natively in GTM GOAT (`get_play event_to_action`); with any agent via the GTM GOAT MCP.
Start: [create a GTM GOAT workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=event_to_action), then connect your agent as the [repo README](../../README.md) describes.

Module 9 of the [chain](README.md). Callable on its own.

## When to use

The user describes a trigger instead of a set: "when a meeting is booked...", "when someone replies...", "when a signal comes in, then...". That is a workflow, not a table and not a sequence.

## KPI

- Main KPI: events (replies, bookings, signals, new records) processed by the workflow within TARGET_RESPONSE_TIME.
- Efficiency KPI: manual touches per processed event.
- Expected range: EXPECTED_RANGE, set from your own baseline; no benchmark here.
- Minimum n: MIN_N events before you judge.
- Stop criterion: stop or rework when the main KPI stays below STOP_THRESHOLD after MIN_N, or when the efficiency KPI exceeds MAX_COST.
- Evidence level: hypothesis.

## Steps

1. **Orient before creating anything.** See [Orient before creating anything](_shared-steps.md#orient) in the shared steps.

2. **Check that it really is a workflow.** Set per row: table. Touch plan per lead over time: sequence. Only "per event" belongs in a workflow. Mixing up the dimension builds an automation that imitates another one, which is exactly what the separation prevents.

   Tools: `list_workflows`, `workspace_capabilities`

3. **Create the workflow with its trigger.** The trigger goes first because it decides which fields are in the context; later steps reference exactly these fields.

   Tools: `create_workflow`

4. **Add deterministic steps; agent steps only where judgement is needed.** Steps you can write down belong in deterministic step types (API call, rows into a table, enroll into a sequence, feed card). An agent step costs model time and is only justified when the single case needs judgement.

   Tools: `add_workflow_step`

5. **Dry run before it goes live.** A workflow is deterministic: the dry run shows exactly the step sequence that will later happen for real, without any effect outside.

   Tools: `run_workflow`, `diagnose_workflow_run`, `list_runs`

## Guardrails

- Handovers are explicit: add_table_rows into a table, enroll_sequence into a sequence, feed_notify into the feed. A workflow never imitates the other building blocks.
- A workflow that triggers messages is subject to the same send gates as any other path.

## Related

- [Inbound lead qualification](../skills/plays/inbound-qualification.md)
- [Website visitor outreach](../skills/plays/web-visitor-outreach.md)
