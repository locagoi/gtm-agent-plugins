---
name: wissen-from-evidence
description: Use at onboarding, after a new call transcript, or when the website or offer changed — "feed the workspace with what we know about this company". Turns call notes, the offer, the website and the CRM record into Wissen assets (ICP, persona, offer, proof, messaging angle) as PROPOSALS, where every statement carries its source and every call quote is verbatim. Unsourced statements are marked as hypotheses or left as open questions. Proposes only; a human approves before anything feeds a prompt.
allowed-tools: Bash, Read, Grep, Glob
---

# Wissen from evidence

Copy and qualification are only as good as the Wissen behind them, and invented Wissen poisons
the campaign quietly: the copy sounds confident, the qualification column agrees with it, and
nobody can say where the claim came from. This skill makes every asset traceable.

**Metric:** share of Wissen assets with at least one source per statement (target 100 %), and
time from source to approved asset.

Obeys the rules in **`closed-loop`**: read freely, write only after a yes, never invent. The
quality bar per asset kind is in **`draft-gtm-play`**.

## 1. Read the sources (read-only)

- **Call notes or transcript** — the strongest source: what the customer said, in their words.
- **Offer or contract** — scope, price logic, promises.
- **Website** — positioning and claims. A fetched page summary is *not* verbatim; mark it so.
- **CRM record** — company, deals, won and lost history.
- **What exists already** — `wissen_asset_list` and `wissen_asset_get`, so you revise instead
  of duplicating.

Derive before asking: do not ask the user for anything these sources already answer. What is
genuinely missing becomes an open question, not a guess.

## 2. Draft one proposal per asset

For each asset kind (`icp`, `persona`, `offer`, `proof`, `messaging_angle`) write:

- `kind`, `name`, `content`
- `belege[]` — one entry per statement: the statement, its type
  (`call` | `website` | `crm` | `offer` | `assumption`), the source with retrieval date, and
  for call notes a **verbatim quote from a single line** (never stitched across speakers)
- `open_questions[]`

Rules:

- An assumption is written as a **HYPOTHESIS**, visibly, never as a fact.
- No persona, signal or reference customer without a source.
- Claims taken from the website ("99.9 % uptime", certifications) are the company's own
  statements; confirm them with the customer before they appear in copy.
- No offer term (trial, discount, guarantee) the offer source does not state, and no claim of
  prior contact with the recipient unless the CRM shows it. Angles end up in copy.

## 3. Check before proposing

- Every quote must appear verbatim in the transcript. A simple string search over the
  transcript text is enough; a quote that is not found is removed or downgraded to a paraphrase
  with its type set accordingly.
- Every asset has at least one source.
- Website and CRM sources are flagged as "not verbatim-checked".

## 4. Propose — never activate

- `propose_wissen_change` with `kind`, `name`, `content`, `begruendung` (why) and `belege`
  (statement → source). It creates a revision that is **not** current; a human approves it on
  the Feed card. It costs nothing and returns the diff to the current version.
- Activating (`wissen_asset_set_status` with `active`) is the owner's decision, never this
  skill's. Pinning the approved assets to a playbook (`playbook_asset_pin`) is a separate step.

## 5. After approval

Keep the sources next to the asset (in your own notes or repo) so the next revision can be
checked against the same evidence. When a new call or a website change arrives, run again and
propose a revision — the diff shows exactly what changed and why.

## Output

Per asset: name · status (proposed) · statements with source type · open questions · the diff
to the current version. Plus one line: share of statements with a source.
