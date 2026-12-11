---
name: local-businesses-from-maps
description: "Use when someone wants to reach local businesses of one trade in one region by email (Google Maps → website and imprint → owner → email sequence). ONE question (trade, region, offer), then autonomous up to the draft. Not when target companies are national or come from LinkedIn."
source: "gtm-goat-catalog/lokale-betriebe-maps"
source_version: 1
main_kpi: "Positive replies per contacted owner"
efficiency_kpi: "Time to a finished draft; credits per owner with a personal address"
expected_range: "EXPECTED_RANGE (set from your own data or a published benchmark)"
min_n: MIN_N_CONTACTED
stop_criterion: "Below MIN_POSITIVE_RATE after min_n contacted owners: stop the arm and change trade, region or offer"
evidence_level: hypothesis
params:
  - name: trade_region_offer
    description: "The ONE input: trade, region and what is offered, in one sentence"
    default: null
    source: null
  - name: trade
    description: "Search term for Google Maps (for example roofers)"
    default: null
    source: "wissen:icp"
  - name: region
    description: "City or district; several places as separate searches"
    default: null
    source: "wissen:icp"
  - name: max_businesses
    description: "How many businesses the first search fetches. Set from your own data."
    default: MAX_BUSINESSES
    source: null
  - name: offer
    description: "What is offered; basis for hook and sequence"
    default: null
    source: "wissen:offer"
tools: [wissen_asset_list, wissen_asset_create, list_templates, apply_template, workspace_table_get, workspace_table_add_source, workspace_table_run_source, list_runs, workspace_table_add_column, workspace_table_dependencies, workspace_table_preflight, workspace_table_run_column, create_sequence, update_sequence, get_sequence, list_workflows]
cost: "Maps search, website and imprint and owner per business are paid, the email search only for fitting businesses. workspace_table_preflight names the cost BEFORE the run; the result shows it. Building sends nothing."
steps:
  - id: understand
    title: "Derive trade, region and offer from ONE sentence, without asking back"
    tools: [wissen_asset_list, wissen_asset_create]
    gate: "Afterwards an icp asset (trade + region) and an offer asset exist"
    check: "Assumptions stand in the result; corrections come afterwards"
    on_error: "Region missing in the sentence: take the one in Wissen; if it is missing there too, take the largest city of the named area and state it as an assumption"
  - id: template
    title: "Install the template local-b2b-gmaps (table + email draft, paused)"
    tools: [list_templates, apply_template, workspace_table_get]
    gate: "apply_template reports table and sequence"
    check: "workspace_table_get shows pre qualification → research → persona (owner or managing director) → enrichment → copy"
    on_error: "Template not applicable: create a table with entity_binding company and continue"
  - id: source
    title: "Attach the Google Maps source (scraping) with trade + region and run it ONCE"
    tools: [workspace_table_add_source, workspace_table_run_source, list_runs]
    gate: "list_runs shows more than 0 new businesses with website or phone"
    check: "Read SAMPLE_ROWS rows: real businesses of the trade in the place, no chains or branches without their own owner, no duplicates"
    on_error: "0 hits: generalise the term (synonym) or take a neighbouring place, once; then report it in the result"
  - id: owner
    title: "Website and imprint → owner or managing director as a person; email only for the person"
    tools: [workspace_table_add_column, workspace_table_dependencies, workspace_table_preflight, workspace_table_run_column]
    gate: "Dry run on SAMPLE_ROWS rows; the owner column returns names of people, not company names"
    check: "Sample: the name appears in the imprint; a role mailbox (info@, contact@) is NOT a substitute for the person"
    on_error: "No owner in the imprint: the row stays without email, do not guess"
  - id: sequence
    title: "Email sequence as a draft: formal, short, a reference to the business, a soft call to action"
    tools: [create_sequence, update_sequence, get_sequence]
    gate: "get_sequence shows stop_on_reply true and release_mode per workspace stance (default auto)"
    check: "Formal salutation with last name; the hook names something concrete about the business; unsubscribe note present; the legal note stands in the result"
    on_error: "release_mode differs from the workspace stance → update_sequence({release_mode}) per stance before anyone is enrolled"
  - id: result
    title: "Show the finished result and the legal note"
    tools: [workspace_table_get, get_sequence, list_workflows]
    gate: "The answer names table and sequence id, number of businesses, number with an owner address, credits per preflight and the legal note"
    check: "Nothing enrolled, nothing sent"
    on_error: "A step failed: still show the result and name the step with its reason"
---

# Local businesses from Google Maps → owner → email

Runs natively in GTM GOAT; with any agent via the GTM GOAT MCP.
Start: [create a workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=local-businesses-from-maps), then connect your agent ([docs](https://www.cegtec.net/en/gtm-goat/docs/interfaces/connecting-agents/?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=local-businesses-from-maps)).

Related: [`plays/local-business-outreach.md`](../../skills/plays/local-business-outreach.md)
describes the same motion with its cost gate in detail; this play is the one sentence,
autonomous version.

## Composition

Modules used, in order (the how lives in the module; this play adds only its own order, gates and parameters):

1. [01-knowledge-from-customer-data](../../modules/01-knowledge-from-customer-data.md): icp and offer from one sentence
2. [03-find-sources](../../modules/03-find-sources.md): Google Maps as the source for local businesses
3. [04-qualify-companies](../../modules/04-qualify-companies.md): real businesses of the trade, no chains
4. [05-find-and-link-contacts](../../modules/05-find-and-link-contacts.md): owner from website and imprint
5. [06-qualify-and-enrich-contacts](../../modules/06-qualify-and-enrich-contacts.md): email only for the person
6. [07-copy-and-sequence](../../modules/07-copy-and-sequence.md): formal draft with a business specific hook

## Purpose

Local businesses (trades, practices, shops) rarely sit in B2B databases, but almost all of
them are on Google Maps. This play turns ONE sentence ("roofers in Springfield, we offer …")
into a table of real businesses, finds the owner as a **person** through website and imprint,
and creates a formal email sequence as a draft.

## Legal note (always show it in the result, before any approval)

Email marketing rules differ by country; check yours before sending. In Germany, for example,
§ 7 (2) no. 2 UWG requires the recipient's **prior express consent** for email advertising,
also between businesses; the only statutory exception is the narrow existing customer rule
(§ 7 (3) UWG). A personal address, a business reference and an unsubscribe link do NOT
replace consent, and small businesses and role mailboxes are the most common complaint
pattern. The play sends nothing: whether and on which legal basis anything is sent is decided
by the human at approval; when in doubt, phone or letter instead of email.

## What this play adds to the modules

1. **understand:** `wissen_asset_list`; if something is missing, `wissen_asset_create` (icp:
   trade + region, offer: offer). State assumptions openly.
2. **template:** `apply_template({kind: "playbook", slug: "local-b2b-gmaps", inputs: {…}})`
   (keys per `list_templates`). Everything paused.
3. **source:** `workspace_table_add_source` with source `scraping` (Google Maps), term = trade,
   place = region, `max_results` = `max_businesses`. ONE `workspace_table_run_source`, check
   `list_runs`.
4. **owner:** website and imprint column, owner or managing director as a person from it; email
   search with a `run_condition` on "owner found". Preflight → dry run → live.
5. **sequence:** three emails as a draft: a reference to the business (hook column), the offer in
   one sentence, a soft call to action. `update_sequence({stop_on_reply: true})` (release_mode
   follows the workspace stance).
6. **result:** table, sequence, cost, legal note, what needs approval.

## Never

- Write to role mailboxes (info@, contact@, office@) as a substitute for the person.
- Treat building as sending; enrollment and sending follow the workspace stance (approval only
  if the stance requires it).
- Send without an unsubscribe note; go past suppression or unsubscribes.
- Use informal address; always the formal salutation with last name.
- Ask in between when trade, region or offer can be derived from the sentence or Wissen.

## Example

Input: "Roofers in Springfield, we offer maintenance contracts for flat roofs." (invented)
→ icp "roofing businesses Springfield", offer "flat roof maintenance contract"; Maps search
returns the businesses; owners found for part of them, emails for fewer (cost from preflight);
three emails as a draft; result with the legal note and "approval needed for N people".

## Done when

- The source returned more than 0 businesses; the owner column ran; email only for people.
- Sequence as a draft, stop_on_reply, approval mode per stance.
- The result shows cost and the legal note; nobody enrolled.
