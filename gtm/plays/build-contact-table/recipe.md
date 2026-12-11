---
name: build-contact-table-recipe
description: "A table should turn a target group into contactable people, for example \"TARGET_COMPANIES companies in your region with a new location signal, decision makers with email, enroll them\". The recipe has fixed gates; every step has a check before the next one costs money. Also the default path for \"find N companies\": company gate and contacts in the same pass; enrollment only on request, into a sequence with manual release."
source: "gtm-goat-plays/tabelle_sauber_bauen"
source_hash: "ad3278f95e0b"
---

# Build a contact table cleanly: from source to enrollment

Runs natively in GTM GOAT (`get_play tabelle_sauber_bauen`); with any agent via the GTM GOAT MCP.
Start: [create a GTM GOAT workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=tabelle_sauber_bauen), then connect your agent as the [repo README](../../../README.md) describes.

## When to use

A table should turn a target group into contactable people, for example "TARGET_COMPANIES companies in your region with a new location signal, decision makers with email, enroll them". The recipe has fixed gates; every step has a check before the next one costs money. Also the default path for "find N companies": company gate and contacts in the same pass; enrollment only on request, into a sequence with manual release.

## KPI

- Main KPI: enrollable contacts per target company.
- Efficiency KPI: credits per enrollable contact.
- Expected range: EXPECTED_RANGE, set from your own baseline; no benchmark here.
- Minimum n: MIN_N companies in the table before you judge.
- Stop criterion: stop or rework when the main KPI stays below STOP_THRESHOLD after MIN_N, or when the efficiency KPI exceeds MAX_COST.
- Evidence level: hypothesis.

## Composition

This play combines:

- [Module 3: discover and attach sources (maximum coverage)](../../modules/03-find-sources.md)
- [Module 4: check companies against the ICP (and signals)](../../modules/04-qualify-companies.md)
- [Module 5: find contacts and bind them to the company](../../modules/05-find-and-link-contacts.md)
- [Module 6: classify the persona, then enrich and validate the email](../../modules/06-qualify-and-enrich-contacts.md)
- [Module 8: bind the sequence and enroll leads](../../modules/08-enrollment.md)
- Shared step: [Orient before creating anything](../../modules/_shared-steps.md#orient)

The steps below are the ones only this play adds.

## Steps

1. **Attach a source and run it ONCE by hand, in measured order.** Rows come from a source, not from manual work, and a source only proves itself with a run. Order follows the measured source ranking (find_companies plans by it; without a measurement, lookalike preview then pool). Live sources (LinkedIn, maps, job boards, scrapers) only when the pool delivers too little, with a named reason: they are slower and cost more per lead. Read the number first, then build columns.

   Tools: `workspace_table_create`, `workspace_table_add_source`, `list_runs`, `workspace_table_get`

   Check before the next step: The run delivered rows (list_runs), and SAMPLE_ROWS rows in workspace_table_get look like the target group: industry, region, size. No duplicates of the same domain. For "find N companies" the pass does NOT end here: company gate and person (contacts) belong in the same pass. A pool filter by industry and size is not qualification. Signal and enrollment only on request.

2. **Company gate: ICP check as a research agent column against your Wissen.** The gate stands BEFORE everything that costs. Default is a research agent column (enrichment, category company_research) with output_schema { fits: boolean, reason: string, source: string (URL of the evidence) }: it reads the website and public sources, decides yes or no and backs it up; reason and source sit in the cell. The rule comes from the pinned ICP asset. A cheaper decision column only on the user's explicit choice (it answers "too uncertain" on thin input instead of a verdict). Without an ICP asset (fresh workspace) the ICP comes from the user's sentence, written into the prompt as a rule and named as an assumption in the chat; no stop. auto_run true. Every later column gets this verdict as its run_condition.

   Tools: `wissen_asset_get`, `workspace_table_add_column`, `workspace_table_run_column`

   Check before the next step: Sample of SAMPLE_ROWS (row_ids, workspace_table_preflight first, set max_credits): does the verdict for these companies match your own judgement? Does the reason carry real evidence (source)? Is the yes share plausible (neither none nor all)? If every verdict is identical, a placeholder is usually empty.

3. **Signal with date AND link, only for companies that passed the gate.** A signal is the hook of the message. Without a date nobody knows whether it still holds (an old job opening is long filled); without a link nobody can check it and the copy has nothing verifiable to quote. The output_schema requires both fields.

   Tools: `workspace_table_add_column`, `workspace_table_run_column`, `workspace_table_get`

   Check before the next step: In the sample every filled cell carries a date and a link that opens. Signals older than the agreed window (MAX_SIGNAL_AGE_DAYS) are excluded by a gate, never carried into the copy.

4. **Find the person and bind them to the company.** Cheapest first: the imprint contact column for the managing director name, then the pool for a verified address (or lookalike contacts). Both with run_condition on the company gate and auto_run true, so they cascade behind the gate. find_leads_at_company (live, slow) only for companies the pool does not know. Every person becomes a row of the contact table with a relation to the company row; otherwise they drop out of every evaluation and the copy cannot reach the company cells.

   Tools: `workspace_table_add_column`, `find_leads_at_company`, `workspace_table_run_column`, `workspace_table_get`

   Check before the next step: At most MAX_CONTACTS_PER_COMPANY people per company, the role matches the persona, every contact row has a filled relation to the company. Required fields for lead creation only what the copy really needs, otherwise zero leads are created.

5. **Email: the person first, company address only as fallback, never glued together.** The personal address comes from an enrichment column (contact_enrichment, waterfall). The CHOICE is made by a send contact column (category resolve_contact, personal_email_column = the enrichment, company_email_fallback: true): personal first, company address only without a hit. A formula like `{{cell.a}}{{cell.b}}` is not a waterfall: if a hit arrives late, two addresses end up in one cell.

   Tools: `workspace_table_add_column`, `enrich_contact`, `workspace_table_run_column`, `workspace_table_preflight`

   Check before the next step: workspace_table_preflight reports no 'adressen_verklebt' finding; in the sample no cell contains two '@', and the column shows whether the address is personal or company.

6. **Validate, and gate on the result.** An unvalidated address costs deliverability, and that hits every campaign of the sender. An email_validation column checks the CHOSEN address; enrollment gates on status valid and excludes catch-all when the channel requires it.

   Tools: `workspace_table_add_column`, `validate_email`, `workspace_table_run_column`, `workspace_table_run_health`

   Check before the next step: Read the distribution: share valid, invalid, catch-all. If invalid is high, the error usually sits one stage earlier (wrong domain, guessed pattern). Fix it there, not here.

7. **Salutation with a capable small model, and a hard format gate before it ships.** The salutation is the first line the human reads. The tiniest models write the prompt back into the cell. So: a capable small fast model, one line, the rule in the prompt (the formal salutation of your language, surname only, a neutral fallback when unsure). Enrollment gates on the FORM (for example contains your salutation phrase), not only on is_not_empty: a prompt echo is not empty either.

   Tools: `workspace_table_add_column`, `workspace_table_run_column`, `workspace_table_get`

   Check before the next step: Read every sample: exactly one line, surname not first name, no explanation, no trailing comma. If many rows are empty, first check whether the gate before it (address, validation) blocks. Do not repair the salutation.

8. **Check the history: whoever was contacted or replied stays out.** A lead must never enter the same sequence twice, and automatic enrollments skip leads that already replied. A formula column `{{lead.status}}` makes the history visible in the row; enrollment gates on status pending. Blacklist and opt out are checked fail closed by the platform at send time; the column makes it visible BEFORE the run.

   Tools: `workspace_table_add_column`, `list_enrollments`, `list_blacklist`, `get_lead`

   Check before the next step: How many rows drop out because of history, and on a sample: why (enrolled, replied, blocked)? Zero drop outs on a known audience is suspicious.

9. **Enroll: acceptance check with a goal, then a small batch.** The enroll column is the last column and the only one that turns rows into sending. auto_run stays off until the first batch has been read. New sequences start with release_mode auto (enrollments active at once): for human release set release_mode manual and read it back with get_sequence BEFORE the enroll column runs. Then every enrollment is created paused, prepare_sequence_release builds the release card, and release happens only on a click. workspace_table_preflight with expect ['enrolls_leads'] is the done check: the table is finished when findings is empty.

   Tools: `get_sequence`, `workspace_table_add_column`, `workspace_table_preflight`, `workspace_table_run_column`, `prepare_sequence_release`, `get_campaign_stats`

   Check before the next step: preflight with expect ['enrolls_leads'] without findings; first batch of at most FIRST_BATCH_ROWS rows, then read the enrollments and the preview of a real message before the column runs for all rows.

## Guardrails

- Every paid run needs max_credits; before it the sample via row_ids and, for the whole chain, workspace_table_preflight.
- A gate points only at columns LEFT of itself. A gate that blocks silently is worse than an error; run_health names the reason.
- Never compose the send address by formula: person before company is chosen by the resolve_contact column.
- The salutation and every other AI line that ends up in a message needs a FORM gate before enrollment, not only is_not_empty.
- Enrollment is the only step that sends: small batch, auto_run off until the result is read; human release (release_mode manual, checked with get_sequence) when the workspace or the user asks for it.

## Related

- [Local business outreach](../../skills/plays/local-business-outreach.md)
- [Job openings](../../skills/plays/job-openings.md)
