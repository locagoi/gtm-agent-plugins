---
name: positive-reply-plan-deck
description: "Use when a lead replies positively to a lead magnet offer: a plan deck built from the pre-discovery master with the workspace deck template, as a draft in the same thread. Not when anything should be sent."
source: "gtm-goat-catalog/positive-leadmagnet-playbook"
source_version: 1
owner: platform
main_kpi: "Meetings per positive reply after the deck"
efficiency_kpi: "Credits per plan and minutes from trigger to draft"
expected_range: "EXPECTED_RANGE (set from your own baseline)"
minimum_n: MIN_N
stop_criterion: "the deck check fails twice for the same case, or credits per case reach MAX_CREDITS_PER_CASE"
evidence_level: hypothesis
params:
  - name: master
    description: "The pre-discovery master (fixed blocks plus variable fields, version and hash); the automation uses ONLY this master"
    default: "pre-discovery v1"
  - name: deck_template
    description: "The workspace deck template (build.py, base.css, assets, fonts, data) plus brand CSS (theme-deck.css, tokens.css); its location is stored in the workspace knowledge"
    default: null
    source: "wissen:deck-vorlage"
  - name: second_memory
    description: "The workspace's second memory (companies, people, meetings); its location is stored in the knowledge. Without a readable path in the run it is a gap"
    default: null
    source: "wissen:zweites-gedaechtnis"
  - name: customers
    description: "ALL customers of the workspace, current and past (CRM won plus knowledge), for the logo wall"
    default: null
    source: "wissen:proof"
  - name: max_trigger_age_months
    description: "Maximum age of a trigger event for a target company"
    default: MAX_TRIGGER_AGE_MONTHS
  - name: budget_credits
    description: "Credit cap per case (contacts); stop when reached and deliver the real state"
    default: MAX_CREDITS_PER_CASE
  - name: positive_intents
    description: "Classifications that trigger the skill"
    default: ["interested", "meeting_request"]
tools: [get_lead_intelligence, get_lead_thread, get_company_intelligence, graph_suche, graph_umfeld, wissen_asset_list, wissen_asset_get, playbook_assets_list, get_similar_cases, list_deals, search_pool, get_pool_contacts_by_domain, get_contacts, list_company_buying_signals, read_page, search_web, sender_booking_link, mailbox_list, mailbox_thread, store_playbook_deck, draft_leadmagnet_reply]
cost: "Reading the brain, knowledge and pool costs nothing; contacts via get_contacts depend on the source (pool first); model tokens of the agent. Cap per case: budget_credits. The deck is built by the deck template, not by a paid document run."
kpi: "Meetings per positive reply (baseline: the TARGET_BASELINE_DAYS before); time from trigger to draft (target at most TARGET_DRAFT_MINUTES); credits per plan"
steps:
  - id: understand
    title: "Understand the reply and the customer, from the GTM brain, in the customer's language"
    tools: [get_lead_intelligence, get_lead_thread, get_company_intelligence, graph_suche, graph_umfeld, read_page]
    gate: "The reply is positive (positive_intents) and not yet served; market, challenges, goal, current process, tools and roles are noted with a source; customer_terms[] collected"
    check: "Every statement carries a source (internal_source); customer_terms come from website, thread, meeting notes or the second memory"
    on_error: "Negative, unsubscribe or unclear: no draft. Something missing in the brain: put the gap in the internal note and report it as a finding, never invent; external research only as a marked fallback"
  - id: lead_list
    title: "Companies with a trigger: per company trigger, date, contact role, recommended opener. Pool first"
    tools: [search_pool, list_company_buying_signals, get_pool_contacts_by_domain, get_contacts, read_page, search_web]
    gate: "Every company has a trigger with a date within max_trigger_age_months and a source, a contact (role; name only when proven) and an opener; cost per lead logged; total below budget_credits"
    check: "Date per row against today; companies without a trigger are dropped, not padded; the headline states the insight, not a count"
    on_error: "Budget reached: stop, deliver the real state; the number of companies only in the internal note"
  - id: deck
    title: "ONE deck from the pre-discovery master with the deck template"
    tools: [wissen_asset_list, wissen_asset_get, playbook_assets_list, get_similar_cases, list_deals, store_playbook_deck]
    gate: "Deck data in the section order of the master, MIN_SLIDES to MAX_SLIDES slides with a title, fixed blocks unchanged; store_playbook_deck reports ok and the master header"
    check: "store_playbook_deck without pdf_base64 = check ok; after building with the template the same call with pdf_base64 returns an asset_id"
    on_error: "The check reports errors: fix the deck data, never bypass. Template not reachable in the run (no browser in the production process): deck data as the result, NO substitute layout, no draft"
  - id: draft
    title: "Reply DRAFT in the same thread with EXACTLY ONE attachment (the deck PDF). Never send"
    tools: [mailbox_list, mailbox_thread, sender_booking_link, draft_leadmagnet_reply]
    gate: "draft_leadmagnet_reply with lead_id, playbook:true and meeting link, plus EXACTLY one of: mailbox thread: asset_id and thread_id (mailbox_list person:<email>); conversation ran through an external sequencer: deck_link (https), without asset_id and thread_id. Mail from the master with meeting link and sign-up link"
    check: "Mailbox: drafted:true, sent:false, draft_id, exactly one PDF attached. External sequencer: queued:true, sent:false, reply_id, deck_link in the text"
    on_error: "Thread not in the mailbox: if the conversation ran through an external sequencer, use deck_link without thread_id and asset_id; the reply goes for approval into that thread (no attachment there). Otherwise a new thread ONLY with new_thread_reason (provably no thread) and subject 'Re: <original subject>'; note it internally. No meeting link: [MEETING LINK MISSING] and note it"
  - id: internal
    title: "Internal note (output B): everything that does NOT go to the customer"
    tools: [get_lead_intelligence]
    gate: "Gaps, open qualification points, partial states, risks, unchecked items, credits per lead and gaps in the brain are in the internal note or the run result, never in deck or mail"
    check: "Deck and mail pass the checks (store_playbook_deck, draft_leadmagnet_reply playbook:true)"
    on_error: "A term from the internal list in the customer text: rephrase or move it to the note"
---

# Positive reply to a plan deck as a draft (pre-discovery master)

Runs natively in GTM GOAT; with any agent via the GTM GOAT MCP. Start: [create a workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=positive-reply-plan-deck), then connect your agent as described in the repo README.

## Composition

This play composes these modules, in order:

- [01-knowledge-from-customer-data](../../modules/01-knowledge-from-customer-data.md)
- [05-find-and-link-contacts](../../modules/05-find-and-link-contacts.md)
- [09-reply-handling](../../modules/09-reply-handling.md)

## Purpose

A lead replied positively to a lead magnet offer. Within minutes they get ONE deck, built from the **pre-discovery master** with the workspace deck template, as the only attachment to a short reply in the same thread. A human checks and sends. The skill never sends.

Two outputs, strictly separate:

- **Output A, customer document** (deck and mail): only what is valuable for the customer.
- **Output B, internal note** (CRM note, run result): gaps, open qualification points, assessments, "not checked", partial states, risks, unclear decision makers, credits per lead.

## Master: fixed blocks, variable fields

The master carries the fixed structure, the fixed text blocks and the variable fields. After the owner approves it, it is frozen (approval date, hash); the automation uses only this master. Per case only the variable fields change. `store_playbook_deck` and `draft_leadmagnet_reply` check that the fixed blocks are unchanged. A change to the master is a new version with a new approval.

## Deck template: mandatory, no own layout

- Build ONLY with the workspace deck template: `build.py`, `base.css`, `assets/`, `fonts/`, `data/` plus the brand CSS `theme-deck.css` and `tokens.css`. The template's modules and content checks apply.
- Build path: deck data (JSON in the template's format), then `deck-build.py` from this folder (merges base.css, tokens.css and theme-deck.css, calls build.py, stores EXACTLY ONE PDF), then `store_playbook_deck`.
- No ad hoc PDF outside the template for this deck.
- Graphics and processes instead of text; a slide has at most MAX_BULLETS_PER_SLIDE bullets, otherwise it becomes a graphic.
- The production process has no browser: a run inside the product delivers the deck data and stops.

## Outline: title plus five sections

Every slide carries its block and the template module in the deck data; the order is the master's order.

Title slide "<Provider> x <Customer>" (module `titel`): both logos, one sentence on what it is about in the customer's language.

1. **At a glance** (module `herausforderung_loesung`): starting point, goal and a few rows challenge, solution, result.
2. **How we do it**, in this order: platform graphic (module `plattform`: triggers and data, platform, channels with approval, meetings, new customers in the CRM plus learning loop; variable only `signale[]`, `kanaele[]`, `crm`), how we fit into your GTM setup (module `setup_andocken`), **how we work together** (fixed block, timeline in weeks, variable only the weeks), ideal customers (module `zielmarkt`), companies with a trigger on EXACTLY one slide (module `leadliste`: per company trigger, date, contact role, opener; the headline states the insight, not a count), messages with an example (module `zeitstrahl`), what you can expect (module `trichter`, without prices).
3. **References**: logo wall (module `logo_wall`) by category, ALWAYS; ALL customers, current and past, from the template's customer list.
4. **Reference in detail**: ONE reference matching the customer's industry and business model.
5. **Next steps**: meeting link AND sign-up link.

Example: `example-deck.json` in this folder (invented company Acme).

## Sources: GTM brain first

- Content comes from the workspace GTM brain: `graph_suche`, `graph_umfeld`, `get_company_intelligence`, `wissen_asset_list` and `wissen_asset_get`, `playbook_assets_list`, `get_similar_cases`.
- The second source is the workspace's second memory (parameter `second_memory`). A missing page is a gap: report it, invent nothing.
- Every content slide carries `quelle_intern` (tool and ID) internally; the template does not render it.
- External research only as a clearly marked fallback.

## Language: the customer's, plain

- `kunden_begriffe[]` in the deck JSON: their terms, roles, product names and goals as they say them.
- Everyday language, short bullets. No unexplained jargon (signal, ICP, persona, sequence, warm up, placement, lead, outreach), or explain it at once.
- Yardstick: a managing director without sales background understands every slide in seconds.

## Mail: from the master, short, with bullets

- Fixed lines from the master, a few bullets in between, formal register, meeting link and sign-up link.
- Exactly ONE attachment: the deck PDF.

## Steps

1. **understand**: read the GTM brain (`get_lead_intelligence`, `get_lead_thread`, `graph_suche`, `graph_umfeld`, `get_company_intelligence`), the website with `read_page`; collect customer terms.
2. **lead_list**: FIRST `search_pool` and `list_company_buying_signals`, prove triggers with a date, contacts via `get_pool_contacts_by_domain`, then `get_contacts`.
3. **deck**: customers from `list_deals` (won) and knowledge; reference by industry and model from `get_similar_cases` or knowledge; deck data per master; check with `store_playbook_deck`, build with the template, store with `pdf_base64`.
4. **draft**: `mailbox_list(person)`, `mailbox_thread`, `draft_leadmagnet_reply(playbook: true)`: mailbox thread with `asset_id`, external sequencer conversation with `deck_link`.
5. **internal**: internal note with everything that does not go to the customer.

## Never

- Never send. No send, release or enroll tool; the draft waits in the mailbox.
- Never more than one attachment, never a CSV, spreadsheet or other table to the customer.
- Never an offer: no prices, no offer, cost or investment slide, no packages.
- Never quotes from calls or transcripts, only short bullets.
- Never internal assessments in deck or mail.
- Never change a fixed block of the master.
- Never a company without a dated trigger, never an invented contact, never an invented logo.
- Never an own layout instead of the deck template.
- Never buy beyond `budget_credits`; never retry a failed paid call automatically.

## Example

Reply "Send it over, thanks." from a partnerships lead at Acme, a software provider.

1. understand: brain and website give market, challenges, goal; customer terms from the website.
2. lead_list: pool gives companies with a recent trigger, role and opener; pool contacts first.
3. deck: slides per master, logo wall with all customers, one reference from the same industry.
4. draft: master mail with a few bullets, meeting link and sign-up link, draft with one PDF.
5. internal: "some triggers only from job boards, some companies without a decision maker", only in the note.

## Done when

- Draft in the same thread (drafted:true, sent:false) with exactly one PDF, meeting link and sign-up link; for a conversation in an external sequencer, a reply draft for approval in that thread (queued:true, sent:false) with deck_link instead of an attachment.
- The deck comes from master plus deck template, five sections, every slide with a title.
- The internal note names credits per case and all gaps; deck and mail name none.
- The workflow placed the card "Plan for <company> is ready as a draft".

## Evidence

Evidence level: hypothesis. What works in your workspace is decided by the KPI above with your own numbers.
