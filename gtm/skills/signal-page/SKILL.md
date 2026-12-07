---
name: signal-page
description: Use when you want a public page that proves your signal, such as "companies posting a given role" or "companies that just announced funding", and gives the first outbound touch something concrete to point at. Turns a qualified signal table into a page of at least ten real signal companies, each with the evidence and a source link. Reads and drafts run immediately; publishing the page and every send that links to it wait for an explicit yes. Part of the closed loop (see closed-loop); the station between "find and enrich" and "enroll".
allowed-tools: Bash, Read, Grep, Glob
---

# Signal page: the signal list as a page

A cold message that says "I noticed your signal" is a claim. A page that lists a set of
companies with the evidence next to each is proof, and it gives the reader something to
open before they answer. This skill builds that page from the table you already have.

Obeys the rules in **`closed-loop`**: reads are free, publishing and every send that links to
the page waits for an explicit yes, numbers come from tool results, never from memory.

## Parameters

Ask for these once, then reuse them. Never hard code them.

| Parameter | Example | Why |
|---|---|---|
| `signal` | "<the one observable event>" | The one thing every row on the page has in common |
| `icp` | "<your ICP definition>" | Who the page is for |
| `min_rows` | 10 (default, set your own) | The floor. Fewer than this is not a page, it is a teaser |
| `window_days` | 30 | How fresh the evidence must be |
| `utm_campaign` | `signal-<name>` | So clicks from the page are attributable |

## Steps

1. **Read the table.** `workspace_tables_list`, then `workspace_table_get` on the qualified
   signal table. Keep only rows that passed the ICP gate and have a dated, linkable source for
   the signal inside `window_days`. Count them with the real gate, not the raw row count.
2. **Check the floor.** Fewer than `min_rows`? Stop and say so. Hand over to `sourcing-topup`
   with the shortfall; do not pad the page with weak rows.
3. **Draft one entry per company**: name, domain, the signal in one sentence, the date, and the
   source link. Nothing the source does not say. No personal data beyond what the company
   itself published (a public source is fine, a private profile is not).
4. **Draft the page.** Title that names the signal and the window, one intro sentence, the
   entries, and one line saying how the list was built. Every outbound link carries the
   `utm_campaign` parameter. Show the draft; building it changes nothing.
5. **Wait for a yes** before publishing anywhere. Then publish with whatever your site
   supports and read the live page back to confirm it renders and every link opens.
6. **Wire it into the sequence** as a slot value (the page URL), previewed through
   `enroll-outreach` like any other copy change. Leads already mid-sequence are not rewritten.
7. **Measure.** Page visits per message sent, replies from leads who opened the page against
   those who did not. A small sample is "unclear", never a win. Feed the result to
   `optimize-outreach`.

## Rules

- At least `min_rows` real companies, each with a source. Never invent a company, a number or a
  quote to reach the floor.
- A company that asked not to be contacted, or sits on your suppression list, is not listed.
- Refresh on a schedule (`agents-loops-goals`); dropping stale rows is part of the refresh.
- The page is evidence for a motion, not a goal. If visits do not turn into replies, change the
  signal, not the layout.
