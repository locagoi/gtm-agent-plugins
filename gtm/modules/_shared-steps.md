# Shared steps of the modules and plays

Several modules and plays start with the same steps. They live here once; every file links to them.

<a id="orient"></a>
## Orient before creating anything

Table ids, column keys and connected integrations cannot be guessed. Guessing them creates duplicates or calls a module that is not even connected in this workspace.

Tools: `get_setup_status`, `workspace_schema_get`, `workspace_capabilities`

Check before the next step: the target table (or the decision to create a new one), the connected sources and enrichments and the playbook with its channels are named, with real ids from the responses, not guessed.

<a id="learn"></a>
## Learn from what exists: templates and running tables first

What already works here is a better template than anything newly built. Shipped playbook, workflow and table templates bring tested prompts and step chains, and a running table already fits the data and connections of this workspace. `workspace_table_run_health` separates what REALLY delivers values from what merely exists; only that is worth copying. Order: instantiate a template first (one call), otherwise clone a proven table, and only when neither helps build from scratch.

Tools: `list_templates` (without `kind` it returns playbook, workflow and table templates), `workspace_tables_list`, `workspace_table_run_health`

<a id="ask"></a>
## Ask the right questions, and only those

Everything derivable is derived (templates, running tables, CRM data, connected integrations), never asked. Ask only what is a DECISION:

1. The concrete target group: industry, region, size. Without it every source is a bet.
2. Is a row a company or a person? `entity_binding` is decided at creation and later carries columns and enrollment.
3. What counts as QUALIFIED? The criterion becomes the gate of the expensive columns.
4. Which channels, which sender? Written in the playbook if there is one; otherwise a question, never an assumption.

Do NOT ask for a cost frame: within the workspace budget the work runs under the platform's default cap, and the cost shows in the result. Asking what is derivable annoys; guessing decisions produces expensive failed runs.

Tools: `get_setup_status`, `get_playbook`, `wissen_asset_list`, `get_recommendations`

<a id="challenge"></a>
## Challenge, do not just record

An unchallenged playbook produces neatly executed irrelevance, and the sequence multiplies it.

The playbook is grilled on six points: proven pain (a number, quote or case, not merely plausible), trigger ("why now"), the real decision maker, the alternative the buyer compares with (status quo, own build, competitor), available proof, ONE next step.

The copy is grilled on five: a concrete hook from a cell instead of a compliment, only claims you can back, the smallest possible ask (a question is cheaper than a meeting), the first objection answered, a named hypothesis per variant.

If anything is missing, that is a FINDING, not a reason to send anyway.

Tools: `get_playbook`, `wissen_asset_list`, `wissen_asset_get`, `preview_sequence_for_lead`

<a id="build-columns"></a>
## Build columns left to right: gate first, sample of SAMPLE_ROWS, then roll out

Column order is processing order: a column only reads what stands to its LEFT. Every expensive column gets a `run_condition` on the verdict to its left (otherwise you pay for rows sorted out long ago), and every new column first runs on about SAMPLE_ROWS rows (`row_ids`): check prompt and output shape for the price of a sample instead of the whole table. Roll out to the whole column only after that, automation (`auto_run`, `auto_advance`) only once the column stands. Automation amplifies what is there: a good build or an expensive mistake.

Tools: `workspace_table_add_column`, `workspace_table_get`, `workspace_table_run_column`, `workspace_table_run_health`

Placeholders such as `SAMPLE_ROWS` are yours to set; pick a sample small enough to be cheap and large enough to read a pattern.
