---
name: website-visitor-topics
description: "Use when visiting companies of your website should be qualified and their decision makers addressed about their TOPIC (never 'you visited our website'); ONE question, then autonomous up to the draft. Not when no visitor identification is wanted."
source: "gtm-goat-catalog/website-besucher-outreach"
source_version: 1
main_kpi: "Positive replies per contacted decision maker"
efficiency_kpi: "Credits per decision maker with an address; share of drafts without any reference to the visit (target: all)"
expected_range: "EXPECTED_RANGE (set from your own data or a published benchmark)"
min_n: MIN_N_CONTACTED
stop_criterion: "Below MIN_POSITIVE_RATE after min_n contacted decision makers, or any draft that mentions the visit reaches a send: stop and rewrite"
evidence_level: hypothesis
params:
  - name: offer_and_target
    description: "The ONE input: what is sold and to whom (optionally the website)"
    default: null
    source: null
  - name: target_group
    description: "ICP that visiting companies are checked against"
    default: null
    source: "wissen:icp"
  - name: persona
    description: "Roles that are addressed"
    default: null
    source: "wissen:persona"
  - name: lookback_hours
    description: "How far back visits are read. Set from your own data."
    default: LOOKBACK_HOURS
    source: null
tools: [wissen_asset_list, wissen_asset_create, research_company, list_integrations, connect_integration, get_website_visitors, get_visitor_details, workspace_table_create, workspace_table_add_row, workspace_table_get, workspace_table_add_column, workspace_table_dependencies, workspace_table_preflight, workspace_table_run_column, create_sequence, update_sequence, get_sequence]
cost: "Company gate, decision maker and email per visiting company are paid; reading visitors costs no credits with your own key. workspace_table_preflight names the cost BEFORE the run. Building sends nothing."
steps:
  - id: understand
    title: "Derive offer, ICP and persona from ONE sentence + website, without asking back"
    tools: [wissen_asset_list, research_company, wissen_asset_create]
    gate: "icp, persona and offer asset exist"
    check: "Assumptions stand in the result"
    on_error: "Website unreadable: derive from the sentence, name the gap"
  - id: visitors
    title: "Check visitor identification; without a connection give the connect link and still build the rest"
    tools: [list_integrations, connect_integration, get_website_visitors, get_visitor_details]
    gate: "get_website_visitors returns companies OR the connect_integration link stands in the result"
    check: "Own company, service providers and bots (hosting, cloud) are not in the list"
    on_error: "No key: still create table, columns and sequence; the source stays empty until connected"
  - id: table
    title: "Company table with the visit topic per company (which pages), company gate"
    tools: [workspace_table_create, workspace_table_add_row, workspace_table_add_column, workspace_table_dependencies, workspace_table_preflight, workspace_table_run_column, workspace_table_get]
    gate: "Per row domain + visited pages or topic; gate column true or false against the ICP; dry run on SAMPLE_ROWS rows"
    check: "Read all SAMPLE_ROWS sample rows against the criteria (even if all are true or all false); competitors and own partners are false"
    on_error: "Gate never fires: a formula column on the score and gate on it"
  - id: decision_maker
    title: "Find the decision maker per gate=true company, email only for the person"
    tools: [workspace_table_add_column, workspace_table_preflight, workspace_table_run_column]
    gate: "run_condition gate equals \"true\"; preflight cost in the result"
    check: "Sample: the person matches the persona; no role mailbox as a substitute"
    on_error: "No decision maker: the company stays without a contact, do not guess"
  - id: sequence
    title: "Sequence as a draft: refer to the TOPIC of the visited pages, never to the visit"
    tools: [create_sequence, update_sequence, get_sequence, workspace_table_add_column, workspace_table_run_column]
    gate: "stop_on_reply true, release_mode per workspace stance (default auto); a check column 'mentions the website visit?' is false for ALL drafts"
    check: "No sentence like 'you visited our website', 'we saw that you …', 'your visit'"
    on_error: "A draft mentions the visit: rewrite it to the topic and check again before the result is shown"
  - id: result
    title: "Show the finished result"
    tools: [workspace_table_get, get_sequence]
    gate: "The answer names the legal note, table and sequence id, number of companies, number gate=true, number of decision makers, credits per preflight, open assumptions"
    check: "Nothing enrolled, nothing sent"
    on_error: "A step failed: still show the result and name the step with its reason"
---

# Website visitors → decision maker → a conversation about their topic

Runs natively in GTM GOAT; with any agent via the GTM GOAT MCP.
Start: [create a workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=website-visitor-topics), then connect your agent ([docs](https://www.cegtec.net/en/gtm-goat/docs/interfaces/connecting-agents/?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=website-visitor-topics)).

Related: [`plays/web-visitor-outreach.md`](../../skills/plays/web-visitor-outreach.md) describes
the webhook driven variant with email and LinkedIn; this play is the one sentence, draft only
version with the topic rule.

## Composition

Modules used, in order (the how lives in the module; this play adds only its own order, gates and parameters):

1. [01-knowledge-from-customer-data](../../modules/01-knowledge-from-customer-data.md): icp, persona and offer from one sentence and the website
2. [03-find-sources](../../modules/03-find-sources.md): identified visiting companies as the source
3. [04-qualify-companies](../../modules/04-qualify-companies.md): company gate against the ICP
4. [05-find-and-link-contacts](../../modules/05-find-and-link-contacts.md): decision maker per qualified company
5. [06-qualify-and-enrich-contacts](../../modules/06-qualify-and-enrich-contacts.md): email only for the person
6. [07-copy-and-sequence](../../modules/07-copy-and-sequence.md): topic based draft plus the visit check column

## Purpose

A company that reads pages about a topic has that topic on the table right now. This play
fetches the identified visiting companies, checks them against the ICP, finds the decision
maker and creates a sequence that picks up the **topic**, never the visit itself. "You visited
our website" feels like surveillance and costs replies.

## Legal note (show it in the result, before any approval)

Email marketing rules differ by country; check yours before sending. In Germany, for example,
§ 7 (2) no. 2 UWG requires prior express consent for email advertising, also between
businesses; the exception covers existing customers only (§ 7 (3)). The play creates the
email arm as a draft and sends nothing; whether and on which legal basis anything is sent is
decided by the human at approval.

## What this play adds to the modules

1. **understand:** read Wissen; if something is missing, `research_company` on your own domain
   and `wissen_asset_create` (icp, persona, offer).
2. **visitors:** `list_integrations`: is a visitor identification tool connected? Then
   `get_website_visitors({hours: lookback_hours})` and per company `get_visitor_details` for the
   visited pages. Without a connection: `connect_integration` link into the result, keep building.
3. **table:** `workspace_table_create` (entity_binding company), per visiting company
   `workspace_table_add_row` with domain + topic (visited pages). Qualification against the ICP,
   formula column `gate`. Preflight → dry run → live.
4. **decision maker:** contact column with `run_condition` `gate equals "true"`, persona from
   Wissen; email only for the person.
5. **sequence:** three touches as a draft; the hook is the topic of the visited pages, framed as
   an industry question ("Many <industry> teams are working on <topic> right now …"). Then a
   decision column "does the draft mention a website visit?"; every true gets rewritten.
   `update_sequence({stop_on_reply: true})` (release_mode follows the workspace stance).
6. **result:** table, sequence, cost, assumptions, what needs approval.

## Never

- Mention the visit: no "you visited our website", no "we saw", no "your visit".
- Treat building as sending; enrollment and sending follow the workspace stance.
- Use a role mailbox as a substitute for the decision maker.
- Write to your own company, partners, service providers or competitors.
- Use informal address; always the formal salutation with last name.
- Ask in between when the answer can be derived.

## Example

Input: "Acme sells time tracking to trades businesses." (invented) → visiting companies of the
last days, part of them pass the gate, decision makers for fewer, emails for fewer still (cost
from preflight). Hook per company from the visited pages (for example "mobile time tracking on
the building site"); check column: 0 drafts that mention the visit.

## Done when

- Visiting companies are in the table OR the connect link is in the result.
- Gate and decision maker ran; email only for people.
- Sequence as a draft, stop_on_reply, approval mode per stance; no draft mentions the visit.
- Nothing enrolled, nothing sent.
