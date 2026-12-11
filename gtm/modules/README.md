---
name: modules
description: "The user wants not ONE step but the motion: \"build my GTM\", \"set everything up\", \"I want meetings from target group X\". This map names the modules in order; every module is its own play (get_play with the named id) and is worked through SEPARATELY."
source: "gtm-goat-plays/full_gtm_chain"
source_hash: "12c31ee65aa6"
---

# The whole chain: from the customer's data to the scaled winner

Runs natively in GTM GOAT (`get_play full_gtm_chain`); with any agent via the GTM GOAT MCP.
Start: [create a GTM GOAT workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=full_gtm_chain), then connect your agent as the [repo README](../../README.md) describes.

## When to use

The user wants not ONE step but the motion: "build my GTM", "set everything up", "I want meetings from target group X". This map names the modules in order; every module is its own play (get_play with the named id) and is worked through SEPARATELY.

## KPI

- Main KPI: positive replies per week toward TARGET_POSITIVE_REPLIES.
- Efficiency KPI: cost per positive reply.
- Expected range: EXPECTED_RANGE, set from your own baseline; no benchmark here.
- Minimum n: MIN_N sends per angle before you judge.
- Stop criterion: rework the weakest module when the main KPI stays below STOP_THRESHOLD after MIN_N.
- Evidence level: hypothesis.

## Modules in order

- **Orient before creating anything.** See [shared steps](_shared-steps.md#orient).

- **Plan a quantitative goal backwards, then build.** With an explicit goal such as TARGET_POSITIVE_REPLIES positive replies per week: get_goal_plan with the target number, read existing Wissen and benchmark values, mark assumptions. The plan leads back into these modules; it creates nothing itself and is no send or budget approval. Without a numeric goal continue directly with the modules.

  Tools: `get_goal_plan`

- **Ask the right questions, and only those.** See [shared steps](_shared-steps.md#ask).

- **Learn from what exists: templates and running tables first.** See [shared steps](_shared-steps.md#learn).

- **[Module 1: derive Wissen from REAL data](01-knowledge-from-customer-data.md).** ICP, persona and offer are not invented. They come from what the customer already has: CRM wins, running outbound tools, existing lists. A playbook on guessed Wissen produces neatly executed nonsense, and every later check (ICP check, persona classification) inherits the error.

  Tools: `list_leads`, `list_integrations`, `wissen_asset_create`, `get_blueprint`

- **[Module 2: create the playbook and connect 1:n tables](02-playbook-and-workspace-map.md).** The playbook carries channels and pinned Wissen; the tables are its work surfaces. Companies and contacts belong in ONE folder (workbook), connected through relation columns, not two separate worlds.

  Tools: `workspace_object_create`, `get_playbook`, `workspace_table_create`, `playbook_table_link`

- **[Module 3: find sources where the target group REALLY is](03-find-sources.md).** Which source brings coverage depends on the workspace: connected LinkedIn, scrapers, lead databases, own vendor integrations. Discover what is there first, then choose. A source this workspace does not have silently delivers zero rows.

  Tools: `workspace_capabilities`, `list_integrations`, `workspace_table_add_source`, `workspace_table_schedule_source`

- **[Module 4: fetch companies and check them against the ICP](04-qualify-companies.md).** Cheap prefilters first, then the ICP check from Wissen as a research agent column (company_research with output_schema fits, reason, source; a cheaper decision column only on explicit choice), then optional signal columns. Reversing the order pays for companies that drop out right after.

  Tools: `workspace_table_add_column`, `workspace_table_cascade_preview`, `workspace_table_run_column`

- **[Module 5: contacts in a SECOND table of the same folder](05-find-and-link-contacts.md).** Contacts are rows of their own, not columns of the company. They are created ONLY for qualified companies and bound to the company row through a relation column; through it they inherit playbook context and attribution.

  Tools: `workspace_table_create`, `workspace_table_add_column`, `find_leads_at_company`, `playbook_table_link`

- **[Module 6: classify the persona, then email in a waterfall](06-qualify-and-enrich-contacts.md).** First the cheap classification against the persona asset (NO research), then only for fitting contacts the expensive email enrichment plus validation. Without a valid address all further work on the row is lost.

  Tools: `workspace_table_add_column`, `enrich_contact`, `validate_email`, `workspace_table_run_column`

- **[Module 7: copy per channel from Wissen, with variants](07-copy-and-sequence.md).** The texts come from playbook assets and Wissen, not from nowhere; AI columns fill the {{slots}} of the sequence. Several angles mean that later you can measure WHICH one pulls.

  Tools: `wissen_asset_list`, `workspace_table_add_column`, `create_sequence`, `preview_sequence_for_lead`

- **[Module 8: bind the sequence to the table and enroll](08-enrollment.md).** Creating sends nothing. Sending starts only at enrollment through the terminal enroll column: the same contactability check for all channels, fail closed.

  Tools: `workspace_table_add_column`, `update_sequence`, `workspace_table_run_column`

- **[Module 9: reply handling and event workflows](09-reply-handling.md).** What happens after the reply does not belong in the sequence: a workflow reacts to the event and can branch, check, book. Without it replies sit in the inbox and the run ends at sending.

  Tools: `list_templates`, `install_workflow_template`, `create_workflow`, `run_workflow`

- **[Module 10: measure what pulls and scale the winner](10-measure-and-scale-winners.md).** The chain only closes here: which angle, which persona, which source brings positive replies? Then source the same signature again. Scaling means repeating a RECOGNISED cause, not more volume.

  Tools: `get_campaign_stats`, `get_funnel`, `find_companies`

## Guardrails

- Module by module: every module has its own play with the real tools and reasons; this map does not replace it.
- Do not reinvent what exists: check templates and running tables first (learn), then build.
- Tables are built left to right, every expensive column behind a run_condition, every new column first on about SAMPLE_ROWS rows (row_ids). Automation only once the column stands.
- Every paid run needs max_credits, every live run is preceded by a dry run. In EVERY module, not only at the start.
- Contacts ONLY for qualified companies, enrichment ONLY for fitting contacts, enrollment ONLY with finished copy. Every skipped stage is paid by the customer in credits or reputation.
- Nothing sends by itself: creating is not sending. Sending starts at enrollment and passes the contactability check.

Steps shared by several modules and plays live once in [_shared-steps.md](_shared-steps.md). Thresholds are placeholders you set for your own workspace (`SAMPLE_ROWS`, `FIRST_BATCH_ROWS`, `MAX_CONTACTS_PER_COMPANY`, `MAX_SIGNAL_AGE_DAYS`, `TARGET_COMPANIES`, `TARGET_POSITIVE_REPLIES`, `EXPECTED_RANGE`, `MIN_N`, `STOP_THRESHOLD`, `MAX_COST`).

## Source and sync

Each file carries `source` (the play id in GTM GOAT) and `source_hash` in its front matter. `source` and `source_hash` are maintained by the vendor's mirror.

## Placeholders

Numbers that depend on your market are placeholders, never defaults copied from someone else:

- `SAMPLE_ROWS`, `CHECK_ROWS`: rows in a test sample and rows read per outcome before a whole column runs.
- `MEASURE_WINDOW_DAYS`, `MEASURE_WINDOW_WEEKS`, `WINNER_WINDOW_DAYS`: windows for measuring and for calling a winner.
- `EMAILS_PER_PERSONA`, `LIST_LIMIT`, `MAX_FIRST_BATCH`: sequence length, list size, first enrolled batch.
- `MIN_*`, `MAX_*`, `TARGET_*`, `EXPECTED_RANGE`: thresholds, caps, targets and ranges.

Set them from your own baseline or a published benchmark you can cite.
