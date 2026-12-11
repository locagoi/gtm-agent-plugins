---
name: daily-lead-supply
description: "Use every evening to fill tomorrow's open first contact capacity with fresh, enriched leads: measure the gap, attach ICP sources to the playbooks that work, check the cascade, report in three lines."
source: "gtm-goat-catalog/lead-nachschub"
source_version: 1
main_kpi: "Fill rate of tomorrow's open first contact capacity"
efficiency_kpi: "Credits per enrollable lead"
expected_range: "EXPECTED_RANGE (set from your own data or a published benchmark)"
min_n: MIN_N_WORKDAYS
stop_criterion: "Credits per enrollable lead above max_credits_per_lead, or a complaint signal: the source goes to cadence off"
evidence_level: hypothesis
params:
  - name: target_fill_rate
    description: "Share of tomorrow's open first contact slots that should be filled. Set from your own data."
    default: TARGET_FILL_RATE
  - name: icp
    description: "ICP, personas and playbook priorities of the workspace. Read from Wissen, never from this skill."
    default: null
    source: "wissen:icp"
  - name: exclusions
    description: "Hard exclusions of the workspace (industries, sizes, warned segments, customers and open deals, address types). A Wissen asset the table gates already carry."
    default: null
    source: "wissen:icp"
  - name: winner_threshold
    description: "A playbook counts as working below this many messages per positive reply (WINNER_WINDOW_DAYS days). Set from your own data."
    default: MAX_MESSAGES_PER_POSITIVE
  - name: max_credits_per_lead
    description: "Stop a source as soon as it costs more credits per enrollable lead. Set from your own data."
    default: MAX_CREDITS_PER_LEAD
  - name: countries
    description: "ISO 2 country codes for EVERY source. Without a country a live provider may search the wrong market."
    default: null
  - name: email_daily_capacity
    description: "First email slots per day while list_senders returns no email limit (daily_limit null). Take the value, with its source, from your agent configuration."
    default: null
  - name: report_only
    description: "true = measure, preview, report and attach NO source (first evening, dry run, morning check)."
    default: true
tools: [list_senders, get_campaign_stats, get_reply_rate_breakdown, list_runs, get_job_status, wissen_asset_list, wissen_asset_get, playbook_tables_list, workspace_tables_list, workspace_table_get, workspace_table_run_health, workspace_table_preflight, workspace_table_list_sources, workspace_table_add_source, workspace_table_schedule_source, save_as_template, workspace_table_from_template, list_blacklist, presend_guard_get_settings, get_cost_summary, list_system_issues, report_issue, create_feed_action]
cost: "Measuring, checking and previewing cost nothing. Credits are spent only when a paid source runs or the enrichment columns of the cascade compute new rows. Each source is capped with max_credits = gap × max_credits_per_lead."
kpi: "Fill rate of tomorrow's open first contact capacity per workspace (target at least target_fill_rate on workdays) at credits per enrollable lead at most max_credits_per_lead"
steps:
  - id: measure_capacity
    title: "Measure tomorrow's gap: open first contact slots per channel"
    tools: [list_senders, get_campaign_stats, list_runs, get_job_status]
    gate: "Per channel, capacity, expected follow up steps and the gap stand as numbers WITH a source; anything unreadable is marked unknown (never 0)"
    check: "LinkedIn capacity = sum of daily_limit of senders with linkedin_account.usable and without a linkedin_limit.state limited past tomorrow morning; email = daily_limit, otherwise the parameter email_daily_capacity (name the source); buffer per sequence from the last run of the supply watcher (list_runs, get_job_status), not computed by hand"
    on_error: "Capacity of a channel unreadable: list the channel as unknown and attach nothing for it. Do not estimate."
  - id: pick_winners
    title: "Find the working playbooks and their tables"
    tools: [get_reply_rate_breakdown, get_campaign_stats, wissen_asset_list, wissen_asset_get, playbook_tables_list, workspace_tables_list]
    gate: "Every chosen playbook is below winner_threshold messages per positive (WINNER_WINDOW_DAYS days, n named), is not on the exclusion list and has exactly one table with an enroll column into an active sequence that get_campaign_stats lists neither as stalled nor as unavailable"
    check: "List playbook → table → sequence with messages per positive and n; priorities taken from the ICP asset; no warned segment included"
    on_error: "No playbook meets the threshold: take the one with the best rate at sufficient n and say so in the report; without any n attach nothing"
  - id: check_cascade
    title: "Check that every winner table's cascade runs by itself up to the enroll column"
    tools: [workspace_table_get, workspace_table_run_health, workspace_table_preflight, list_blacklist, presend_guard_get_settings]
    gate: "workspace_table_preflight with expect [runs_daily, enrolls_leads] has no blocker; run_health shows an error rate per column and no rows stuck behind an open gate; the hard gates (suppression list, role and private addresses, CRM customer or open deal, UNQUALIFIED, excluded segment) exist as gate columns before the enroll column"
    check: "Per table: auto_run per stage yes or no, error rate per column, stuck rows, missing gates, each with the column where the cause sits (traced to the left)"
    on_error: "Break found: name the cause (column, rule, number), file report_issue and do NOT feed this table a source today. Never trigger cells by hand."
  - id: preview_sources
    title: "Choose sources for the gap: pool first, live only as a fallback, always with a country"
    tools: [workspace_table_list_sources, workspace_table_add_source, workspace_table_preflight]
    gate: "Every winner table has a preview (lookalike or pool with preview, or preflight with max_credits) whose expected enrollable leads cover the gap at credits per lead at most max_credits_per_lead; every live source carries country or location from countries"
    check: "Per source: kind, country, expected rows, expected enrollable leads, credits per lead; a live source without a country is dropped"
    on_error: "Preview empty or too expensive: try the next source in the same order; if none fits, leave the gap open in the report"
  - id: attach_sources
    title: "Attach the chosen sources to the winner tables (skipped when report_only)"
    tools: [workspace_table_add_source, workspace_table_schedule_source, save_as_template, workspace_table_from_template]
    gate: "report_only is false AND the workspace stance allows the step (the platform gate decides at call time; no extra question of your own); every paid source carries max_credits = gap × max_credits_per_lead"
    check: "Per attached source: job_id or source_id, cap, table; a new table only for a NEW segment and only as a clone of a winner table"
    on_error: "Gate refuses: quote the reason in the report, do not work around it; error: do not repeat the source"
  - id: verify_run
    title: "Verify the run: did new companies flow through the cascade, and what did it cost"
    tools: [list_runs, get_job_status, workspace_table_run_health, get_cost_summary, list_system_issues, workspace_table_schedule_source, report_issue]
    gate: "Per source, new rows, enrollable leads and credits per lead are known; if a value is above max_credits_per_lead or a new complaint or legal warning signal appears, the source is set to cadence off with a reason and the alarm is filed"
    check: "Credits from get_cost_summary, not estimated; every switch off carries a reason; the alarm is filed via report_issue"
  - id: report
    title: "Report in at most three lines"
    tools: [create_feed_action]
    gate: "One Feed card of at most three lines: capacity tomorrow per channel · new in the cascade / enrolled · fill rate % and best source with credits per lead"
    check: "Every number comes from a tool result of this run; unknowns stay unknown"
---

# Daily lead supply

Runs natively in GTM GOAT; with any agent via the GTM GOAT MCP.
Start: [create a workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=daily-lead-supply), then connect your agent ([docs](https://www.cegtec.net/en/gtm-goat/docs/interfaces/connecting-agents/?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=daily-lead-supply)).

Related: [`sourcing-topup`](../../skills/sourcing-topup/SKILL.md) covers the same need interactively; this skill is the scheduled evening version.

## Composition

Modules used, in order (the how lives in the module; this play adds only its own order, gates and parameters):

1. [10-measure-and-scale-winners](../../modules/10-measure-and-scale-winners.md): which playbooks work (messages per positive)
2. [03-find-sources](../../modules/03-find-sources.md): sources for the gap, pool first
3. [04-qualify-companies](../../modules/04-qualify-companies.md): company gate in the winner table
4. [05-find-and-link-contacts](../../modules/05-find-and-link-contacts.md): contacts linked to the company
5. [06-qualify-and-enrich-contacts](../../modules/06-qualify-and-enrich-contacts.md): enrichment and validation in the cascade
6. [08-enrollment](../../modules/08-enrollment.md): enrollment only through the enroll column

## Purpose

Every evening, fill the next day's open first contact capacity (email and LinkedIn) with
fresh, fully enriched leads, without manual work on columns. A table is built so that new
companies from an attached source run through enrichment into the enroll column by
themselves. The skill (1) measures the gap, (2) attaches new sources with an ICP filter to
the tables of the playbooks that work, (3) checks that the cascade really runs through, and
reports breaks at their cause. Enrollment happens only through the enroll column and so
through the platform's send gates.

Everything workspace specific (ICP, personas, priorities, exclusions, credit caps, email
capacity) comes from Wissen assets and the agent configuration, never from this text.

## Steps

1. **Measure the gap.** `list_senders({})`: LinkedIn capacity = sum of `daily_limit` of the
   senders with `linkedin_account.usable: true`; a sender with `linkedin_limit.state: "limited"`
   and `resets_at` after tomorrow morning does not count. Email: `daily_limit` where set,
   otherwise the parameter `email_daily_capacity` with its source.
   `get_campaign_stats({ by_sequence: true, days: 7 })` returns sends per day (own sequencer
   and external providers separately, never added up); the sends of the last workday
   approximate the slots already bound tomorrow. Gap = capacity minus bound slots. Read the
   buffer per sequence from the last run of the supply watcher (`list_runs`, `get_job_status`)
   instead of computing it.
2. **Pick winners.** `get_reply_rate_breakdown({ group_by: "playbook", days: MEASURE_WINDOW_DAYS })` gives
   messages per positive and n. Working = below `winner_threshold`. Priorities and exclusions:
   `wissen_asset_list({ type: "icp" })`, `wissen_asset_get`. Then `playbook_tables_list` gives
   the table with the enroll column into the playbook's active sequence. If that sequence (or
   the enroll column) shows up in `get_campaign_stats` under `stalled` or `unavailable`, the
   provider has paused the campaign and new leads would sit there: the table gets no source,
   the finding goes into the report.
3. **Check the cascade.** Per winner table
   `workspace_table_preflight({ table, expect: ["runs_daily", "enrolls_leads"] })` and
   `workspace_table_run_health({ table })`. Required: `auto_run` on every stage up to the
   enroll column, the table with `auto_advance`, no rows stuck behind a gate that has since
   opened, error rate per column named. The hard gates must exist as columns BEFORE the enroll
   column (suppression list, no group, role or private addresses, customer or open deal in the
   CRM, UNQUALIFIED, warned segment). The skill does not build them; it checks that they exist
   (`list_blacklist`, `presend_guard_get_settings` to cross read). A break is reported at its
   cause (`report_issue`); that table gets no source today.
4. **Preview sources.** `workspace_table_list_sources({ table })` shows what already runs.
   Order: `lookalike` (from the playbook's positives, `preview: true`) → `pool` with `country`,
   industry, size, `nur_unkontaktiert: true` → live sources only as a fallback (`lead_sourcing`,
   `scraping`, signals), each with a country from `countries`. Costs up front via
   `workspace_table_preflight` with `max_credits`.
5. **Attach** (only when `report_only` is false). Once:
   `workspace_table_add_source({ table, source, …, max_credits })`; recurring:
   `workspace_table_schedule_source({ table, source, cadence: "daily", max_credits })`.
   `max_credits` = gap of this table × `max_credits_per_lead`. Whether the step may run without
   a human is decided by the platform gate at call time (the workspace stance); the skill does
   not ask by itself and does not work around a refusal. A new segment gets a new table only
   as a clone of a winner table (`save_as_template` with `kind: "table"`, then
   `workspace_table_from_template`; a paid source arrives there parked).
6. **Verify.** `list_runs({ source: "table", table_id })` and `get_job_status` per source,
   `workspace_table_run_health` for the new rows, `get_cost_summary` for the credits. Credits
   per enrollable lead above `max_credits_per_lead`, or a new complaint signal
   (`list_system_issues`): stop the source with
   `workspace_table_schedule_source({ source_id, cadence: "off", grund })` and file
   `report_issue` as an alarm.
7. **Report.** ONE Feed card (`create_feed_action`), at most three lines: capacity tomorrow per
   channel · new in the cascade / enrolled · fill rate % and best source with credits per lead.

The morning check is the same skill with `report_only: true`: step 1 (capacity today) and
step 6 (what ran through overnight), then the report.

## Never

- Enroll by yourself (`enroll_*`), change sequences or write to a provider past the enroll
  column. Enrollment happens only through the enroll column.
- Trigger cells by hand (`workspace_table_run_column`) as the normal case, or patch a break at
  the symptom instead of the cause.
- Work around, weaken or replace a hard gate (suppression list, legal, pre send guard) with a
  check of your own.
- Invent an approval question or threshold of your own; the platform gate applies the stance.
- Run a live source without a country.
- Estimate a number no tool returned; unknown is unknown.
- Enroll group, role or private addresses when the workspace exclusions forbid them.

## Example

Evening, Acme workspace with two LinkedIn senders and connected mailboxes. All numbers are
invented.

1. `list_senders` → LinkedIn 30 + 40 (the second is limited until early tomorrow, so it
   counts); email `daily_limit` null → parameter `email_daily_capacity` 500 (source: agent
   configuration). `get_campaign_stats({ by_sequence: true, days: 7 })` → last workday 350
   emails, 30 LinkedIn → gap email 150, LinkedIn 40.
2. `get_reply_rate_breakdown({ group_by: "playbook", days: MEASURE_WINDOW_DAYS })` → playbook A below the
   threshold with enough n, playbook B above it → only A. `playbook_tables_list` → table
   "Region north" with `enroll_email`.
3. `workspace_table_preflight` → no blocker; `run_health` → `email_find` a few failed,
   `enroll_email` 0 stuck. Gates present.
4. `workspace_table_add_source({ table, source: "lookalike", preview: true, lookalike_config: { playbook_id } })`
   → 200 companies, 150 expected enrollable, credits per lead below the cap.
5. (`report_only` false) the same call without `preview`, with `max_credits` = gap × cap
   → job_id.
6. End of run: `get_job_status` → 195 rows; `run_health` → 140 through to `enroll_email`;
   `get_cost_summary` → credits per lead below the cap.
7. Card: "Tomorrow email 500 / LinkedIn 70 open · 140 new up to enroll · fill rate email
   above target, best source lookalike".

## Done when

- The gap per channel is measured with a source or named as unknown.
- Every winner table is checked; every break is reported with its cause.
- Attached sources carry a country and a credit cap; stops carry a reason.
- The Feed card of at most three lines exists.
