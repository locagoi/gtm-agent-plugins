---
name: external-api-to-column
description: "The user names an external tool (\"use data vendor X for this\", \"check the emails with validator Y\", \"create it in our CRM\"), whether we know it or not. There is NO allowlist: any vendor with an API is usable in minutes."
source: "gtm-goat-plays/external_api_to_column"
source_hash: "7333dc4e787d"
---

# Connect any external tool and use it in a table or workflow

Runs natively in GTM GOAT (`get_play external_api_to_column`); with any agent via the GTM GOAT MCP.
Start: [create a GTM GOAT workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=external_api_to_column), then connect your agent as the [repo README](../../../README.md) describes.

## When to use

The user names an external tool ("use data vendor X for this", "check the emails with validator Y", "create it in our CRM"), whether we know it or not. There is NO allowlist: any vendor with an API is usable in minutes.

## KPI

- Main KPI: share of tool calls returning a usable value.
- Efficiency KPI: credits per usable value.
- Expected range: EXPECTED_RANGE, set from your own baseline; no benchmark here.
- Minimum n: MIN_N tool calls before you judge.
- Stop criterion: stop or rework when the main KPI stays below STOP_THRESHOLD after MIN_N, or when the efficiency KPI exceeds MAX_COST.
- Evidence level: hypothesis.

## Composition

This play combines:

- [Module 9: reply handling and event workflows](../../modules/09-reply-handling.md)

The steps below are the ones only this play adds.

## Steps

1. **First look at what is already connected.** list_integrations shows every connection of the workspace including its docs_url. If the vendor is there, no connect is needed; if a custom tool for it already exists (list_custom_tools), no creation either.

   Tools: `list_integrations`, `list_custom_tools`

2. **Connect the vendor: any name, key or vendor MCP.** connect_integration creates the credential slot: api_key for REST (plus docs_url, later the entry point to read the vendor docs), or mcp_url when the vendor has its own MCP endpoint (the most modern path, auth happens at the vendor). Idempotent: calling again rotates the key.

   Tools: `connect_integration`

3. **Read the vendor docs: settle the AUTH FORM first, then build the tool.** Read the docs_url of the connection. FIRST determine the auth form, the most common source of errors: `scheme: "Bearer"` (default on Authorization), a custom header like `header: "X-API-Key"` WITHOUT scheme (the value IS the key), or `scheme: "Basic"` when the vendor expects the key as password (the platform does the base64 encoding; set `username` if the vendor wants a literal user name, or `key_position: "username"`). Encoding a key yourself and pasting it is forbidden: that would be a plain text secret in the config again; a secret in the URL is rejected because run logs keep URLs. Then cast the operation as an http_webhook custom tool with auth: {adapter_id} as a credential REFERENCE. Two cuts: (a) one tool PER OPERATION with a fixed url, sharply describable, ideal for columns that always do the same; (b) ONE tool per vendor with url "https://api.vendor.example/v1{{path}}" and method "{{method}}", so the call picks path and verb and the same slot covers every endpoint. The origin stays hard wired: inputs decide the path, never the host (the key travels with the request). Then test with code against a real case. The description says WHEN and WITH WHAT; it is all the next agent learns. The tool starts as a draft (off); update_custom_tool enabled:true switches on the tested version and puts the release in front of the owner.

   Tools: `create_custom_tool`, `code`, `update_custom_tool`

4. **Use it in a table: one tool column per row.** A column with config {category: 'custom_tool', tool: '<name>', args_template: {...{{cell.*}}...}} runs the tool per row: result in the cell, provenance and cost visible, blacklist brake on lead rows included. Dry run first, then the run.

   Tools: `workspace_table_add_column`, `workspace_table_run_column`

5. **Use it in a workflow: tool_call per event.** The same vendor as a deterministic step: type 'tool_call' with tool_name plus args_template ({{output_key}} paths from the context; a bare {{path}} value keeps its type). run_workflow with dry_run=true shows would_call before anything executes.

   Tools: `add_workflow_step`, `run_workflow`

## Guardrails

- A paid column run ALWAYS needs max_credits; without a cap it does not start. Dry run first (no charge), also for workflows (run_workflow dry_run=true shows would_call).
- code (the test call) is not optional: it is the ONLY proof that auth form, path and response shape are right before the tool hits hundreds of rows. A 401 there is almost always the wrong auth form (Bearer instead of Basic or similar), not a wrong key.
- Secrets belong in the slot (connect_integration), NEVER in tool configs, prompts or traces; auth: {adapter_id} references them at runtime.
- A custom tool is user muscle, not a send path: sending runs only through sequences and enrollment (contactability gate). On lead rows the blacklist brake applies to custom tool columns too.
- TABLE columns ALWAYS run through the REST API (custom tool with key reference), never through the vendor MCP connection. MCP is for agent work and workflow research; column volume (thousands of rows) belongs on direct HTTP calls.
- The tool description is mandatory craft: WHEN to use it, WHAT it pairs with. The next agent (Command, Claude Code, Codex) knows only that.
- Custom audiences (ad platforms' matched audiences): the email never leaves in plain text. These APIs expect a SHA-256 hash of the normalised address, and every platform normalises differently. Use the hash_audience_identifier tool (an agent cannot compute SHA-256 by reasoning), then upload through the already wired custom tool. This path is agent driven only: a custom tool column or a tool_call workflow step cannot hash, because args_template only substitutes values. Phone numbers are deliberately not covered: country specific normalisation is not safely generalisable.
