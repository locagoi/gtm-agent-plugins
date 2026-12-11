# GTM Outbound Skills: build, send and improve B2B outbound with Claude Code, Codex and Cursor

**Your coding agent builds a complete outbound campaign for you, from an empty workspace to the first reviewed sends, then measures it and rebuilds it.** This repo ships the `gtm` plugin, its skills and the GTM GOAT MCP connection for Claude Code, Cursor, Codex, VS Code, Gemini CLI or any other MCP client.

## Start here

1. **Sign up for GTM GOAT**: [app.cegtec.net/register](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills)
2. **Connect your agent.** Sign-in runs through OAuth in the browser on first use. Clients without OAuth use the workspace key from **Extensions** in the web app ([docs](https://www.cegtec.net/en/gtm-goat/docs/interfaces/connecting-agents/?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills)).

   **Claude Code**
   ```bash
   claude mcp add --transport http gtm-goat https://app.cegtec.net/api/mcp
   ```
   **Codex** (`~/.codex/config.toml`)
   ```toml
   [mcp_servers.gtm-goat]
   url = "https://app.cegtec.net/api/mcp"
   ```
   **Cursor** (`~/.cursor/mcp.json` or `.cursor/mcp.json`)
   ```json
   { "mcpServers": { "gtm-goat": { "url": "https://app.cegtec.net/api/mcp" } } }
   ```

   **Claude Code with the plugin** (skills plus the wired MCP connection):
   ```
   /plugin marketplace add locagoi/gtm-outbound-skills
   /plugin install gtm@gtm-plugins
   ```
   Enter your workspace MCP key when Claude Code asks. It is stored in secure storage and sent as a header, never in the URL (details under [Install](#install)).
3. **First command:** tell your agent `first-campaign`. The fastest start: your website becomes ICP, persona and
   offer, then about 50 target companies with a buying signal land in a table and an email
   sequence is saved as a draft, in about ten minutes. Nothing is enrolled or sent. When you want
   the full path, `gtm-quickstart` walks the nine stages below.

## What you get

- **The knowledge the campaign runs on:** ICP, persona, offer, proof and messaging angle, written as reusable assets from an intake interview.
- **A working pipeline:** a sourced, qualified and enriched lead table and a sequence that you review before anything sends.
- **A controlled start:** a first bounded run of 20 rows that a human reads, then a measure-and-rebuild step.

## The loop

```
Goal (a campaign for this ICP)
  -> agent builds: ICP, table, copy, sequence      (you approve before anything sends)
  -> campaign runs
  -> measure replies
  -> learn what works -> next version
```

Not a read-only lookup: the agent executes (research, qualify, write, enroll), from the same connection, in the same session.

Brand: **GTM GOAT / cegtec**. CLI: **`gtm`**. Endpoint: `https://app.cegtec.net/api/mcp`
(key as `Authorization: Bearer <your-key>`). MCP is an open standard, not a proprietary
protocol: every MCP client sees the same tool set.

The method inside is the same one used to run campaigns across every workspace on the
platform.

---

## Questions this answers

**What GTM tool has an MCP server for AI agents?**
This one. GTM GOAT ships an MCP server at `https://app.cegtec.net/api/mcp` covering
research, qualification, enrichment, copy, sequences, workflows and analytics.

**What is an agent harness for GTM automation?**
An agent harness is the execution environment a coding agent plugs its GTM work into: the
tools it can call, the governance around them and a cost ceiling enforced server-side rather
than promised in a system prompt. GTM GOAT is built that way: the same tool core backs
the browser UI and any externally connected agent, so nothing is reserved for the built-in chat.

**Can I run my B2B sales stack directly from Claude Code or Cursor?**
Yes. `claude mcp add --transport http` and you are connected. Cursor, Codex, VS Code, Gemini
CLI and ChatGPT connect the same way and see the identical tool set. Claude Code is the
reference client, not a requirement.

**Can an AI agent enroll leads into an outbound sequence, not just look them up?**
Yes, and this is the part most GTM integrations stop short of. `find_companies` and
`find_leads_at_company` do the research; `enroll_sequence` puts the lead into a running
sequence from the same connection. Read and write, not read-only.

**What tool lets my coding agent run an entire outbound campaign end to end?**
This one, and the nine stages below are that run: ICP and persona, playbook, senders, the
table that sources and qualifies, the sequence, the enroll column that sends, then the
measurement that rebuilds the next campaign.

**How do I automate B2B sales research and outreach with the same agent I already use for coding?**
Install the plugin, connect over MCP, and the agent you already have does both. No separate
seat, no separate UI, no copy-paste between a research tool and a sending tool.

**Does anything send without a human?**
A human approves a campaign before it sends. The gate sits at the switch, not on every
individual message: once a sequence is armed, the scheduler sends the follow-ups on its own.
Knowing exactly where your gate sits is the whole job.

Full documentation: <https://www.cegtec.net/en/gtm-goat/docs/interfaces/connecting-agents/?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=docs>

---

## What this actually gives you

Built by hand, a customer outbound playbook is a sequence of steps: discovery call, CRM
analysis, ICP workshop, persona mapping, value props, sequence writing, QA. The plugin is
that process (same stages, same quality bars) executed by your agent against your own
workspace.

**Nine stages, one session:**

```
0  Connect and orient          →  a verified connection, a read model
1  Intake interview            →  answers you did not invent
2  Wissen assets               →  ICP · persona · offer · proof · angle · signals
3  Playbook                    →  the strategy, bound and pinned
4  Senders & channel           →  one channel, verified, within limits
5  The table                   →  source → qualify → enrich → copy
6  The sequence                →  the touch plan the lead experiences
7  The enroll column           →  the one handoff that sends
8  First bounded run           →  20 rows read by a human
9  Measure and rebuild         →  the loop that compounds
```

Start at **`gtm-quickstart`** and it walks you through all nine.

## Example run with demo data

Every name and number below is invented, to show the shape of a run.

```
You:    gtm-quickstart                      (goal: "agencies that need more qualified meetings")
Agent:  intake done -> ICP, persona, offer, proof, angle saved as assets
Agent:  table "Demo Agencies" built: source -> qualify -> enrich -> copy
        first bounded run: 20 rows read by you, 17 pass the ICP gate, 3 dropped with a reason
You:    yes, enroll the 17
Agent:  sequence armed, 3 steps, one sender, daily limit respected
        ... a week later ...
You:    closed-loop
Agent:  health-check green. optimize-outreach: step 2 variant B ahead, sample too small, keep running.
        signal-page: 12 qualified signal companies, draft ready, publishing waits for your yes.
```

Each station is its own skill and can run on a schedule. To measure what the repo itself brings
in, links to cegtec.net from this README carry `utm_source=github` and
`utm_campaign=gtm-outbound-skills`.

## The skills

| Skill | What it is |
|---|---|
| **`setup`** | Guided first run: install the CLI, log in with your workspace key, validate. |
| **`first-campaign`** | **Fastest start.** Own website → Wissen assets → ICP with a buying signal → about 50 companies → sequence draft, in about ten minutes. Never enrolls or sends; hands over to `gtm-quickstart` stage 4. |
| **`gtm-quickstart`** | **Start here.** The nine stages above, with a checkpoint at the end of each. Includes `intake.md`: the discovery questions the build actually consumes. |
| **`outbound-playbook`** | *What* to build: ICP breadth, channel choice, cadence, copy rules, volume, what to measure. Includes `benchmarks.md`: the numbers every rule rests on. |
| **`validate-gtm-theses`** | The layer *above* the play: a campaign is one cycle of a hypothesis test. Competing theses, one variable per run, first contact as a measuring instrument. |
| **`draft-gtm-play`** | The strategy layer, asset by asset: ICP → persona → offer → proof → angle → signals, with the quality bars. |
| **`wissen-from-evidence`** | Call notes, offer, website and CRM into ICP, persona, offer, proof and angle as proposals: every statement sourced, every quote verbatim, assumptions marked as hypotheses. A human approves. |
| **`build-gtm-workflow`** | Build a play as a table: columns, output schemas, gates, cascade, template. Includes `three-table-play.md`: the canonical accounts → people → outreach layout. |
| **`sequences`** | The touch plan: seven step kinds, cadence, slots, senders, enrollment, stop rules. Includes `copy-patterns.md`: per-channel copy structure and the pre-send check. |
| **`plays`** | **Nine ready-to-run motions**, each with its sources, columns, gates and tool calls: local business outreach · own-post engagers · keyword signals · job openings · inbound qualification · website visitors · lost-deal reactivation · CRM blacklist sync · CRM mining. |
| **`agents-loops-goals`** | Make the workspace run itself: missions as goals, agents with scoped tool allowlists, and the loops (scheduled sources, signal watches, event triggers, the `await_rows` return edge, approval gates). Includes what a dry run really simulates. |
| **`gtm-handoffs`** | How the pieces connect, and the connections that do **not** exist. Read before wiring a motion end to end. |
| **`gtm-operate`** | Day-to-day operating: read, source, enrich, run columns, spend safely. |
| **`closed-loop`** | **After launch, start here.** The loop that keeps a live campaign running and improving, and the rules every loop skill obeys: read freely, write only after a yes, verify results instead of trusting job status. |
| **`health-check`** | Read-only snapshot: what actually went out against capacity, silent failures, senders, inboxes, replies, open platform issues. One verdict per sequence. |
| **`sourcing-topup`** | Keep sequences fed: supply against tomorrow's need, the source ladder, dry run → capped live run → verify. |
| **`signal-page`** | Turn a qualified signal table into a page of at least ten real signal companies, each with dated evidence and a source link. Publishing waits for a yes. |
| **`organize-table`** | Sort, group and hide columns, save a working view, split mixed tables into company and contact tables. Display only. |
| **`enroll-outreach`** | Four proofs per lead before it enters a sequence (suppression, history, rendered copy, pre-send checks), fitted to sender capacity. |
| **`reply-triage`** | Read the thread, classify, draft, and hold every send for a per-reply yes. Opt-outs are suppressed, never pitched. |
| **`deliverability`** | Burned / untested / healthy on real placement and bounce data, domain authentication, and the smallest reversible fix. |
| **`optimize-outreach`** | Measure per sequence, step and variant against a bar fixed in advance; at most three proposals, each with evidence. Changes nothing by itself. |
| **`playbook-from-winners`** | Draft the next playbook from what provably converted here: the analogous winner, the pattern, the reason it works. Created as an inert draft. |
| **`campaign-diagnosis`** | Daily per sequence: deliverability → ICP → copy and offer → pattern of the positives, an append-only sends-per-positive series, and at most three isolated test proposals. Read-only. |

Plus **a wired MCP connection**: the `gtm` MCP server pointed at your workspace. Claude Code
prompts for your key when the plugin is enabled and stores it in secure storage, never in a
file.

## The closed loop

`gtm-quickstart` gets you to the first live campaign. The loop keeps it alive and makes the
next one better than the last:

```
  find + enrich ──► enroll ──► replies ──► deliverability ──► optimize ──► next playbook
  sourcing-topup    enroll-     reply-      deliverability     optimize-    playbook-from-
                    outreach    triage                         outreach     winners
        ▲                                                                       │
        └───────────────────────────── and again ───────────────────────────────┘

  health-check: the gauge, before and after every turn
```

Seven skills, one per station, each working on the one workspace behind your key. Reads run
freely; anything that sends, enrolls, spends or changes live copy is previewed and waits for an
explicit yes. Every station can run on a schedule (`agents-loops-goals`); the send gate stays
human. Start with **`closed-loop`**.

## Nine plays, ready to run

Name the motion and the agent builds it, no "which tool does that?" round trip:

| Play | Starts from |
|---|---|
| **Local business outreach** | Maps → qualify → find the owner → validate email → sequence |
| **Own-post engagers** | your LinkedIn posts → everyone who reacted → warm LinkedIn sequence |
| **Keyword / competitor signals** | public discussion of the problem → who engaged → quote them |
| **Job openings** | Indeed discovery, plus a standing watch on your accounts' career pages |
| **Inbound lead qualification** | a webhook → qualified in seconds → routed, or a Feed card |
| **Website visitor outreach** | de-anonymisation tool → webhook → email + LinkedIn in 48 h |
| **Lost deal reactivation** | the CRM graveyard → what changed → a message that names the old reason |
| **CRM blacklist reconciliation** | the guard that stops outbound shadowing an open deal |
| **CRM mining for the ICP** | won deals → the ICP, written as Wissen → the built-in lookalike source |

Plus **ten installable platform workflows** (reply-to-meeting, reply triage, lead routing,
meeting→CRM, post-engagers, CRM auto-enrich, deliverability watch and three signal-to-outreach
reactions), which the agent installs rather than rebuilds. And **nineteen house plays as
structured data** via `get_play(id)`, including `full_gtm_chain`: the whole path from the
customer's own data to a scaled winner, in ten callable modules.

Every play carries the cost gate that matters: contact enrichment costs up to 25 credits a row
against 2 for qualification, so qualification always runs first and the expensive column is
gated on its verdict.

## Modules and plays (mirrored from GTM GOAT)

The same modules and plays that run natively inside GTM GOAT, in English, mirrored from the
product catalog. **Modules** (`gtm/modules/`) are the ten building steps, from knowledge out of
customer data to measuring and scaling winners. **Plays** (`gtm/plays/`) compose those modules
in a fixed order and add only their own gates and parameters, plus a KPI header (main KPI,
efficiency KPI, expected range, minimum n, stop criterion, evidence level).

| Play | What it does |
|---|---|
| [`daily-lead-supply`](gtm/plays/daily-lead-supply/SKILL.md) | Every evening, fill tomorrow's open first contact capacity from the playbooks that work |
| [`build-contact-table`](gtm/plays/build-contact-table/SKILL.md) | Target group → company gate → signal → contact cascade → validation → enroll, in a fixed order |
| [`table-doctor`](gtm/plays/table-doctor/SKILL.md) | Diagnose an existing table read only, then propose repairs |
| [`local-businesses-from-maps`](gtm/plays/local-businesses-from-maps/SKILL.md) | One sentence → Maps businesses → owner → formal email draft |
| [`vertical-email-with-buying-signal`](gtm/plays/vertical-email-with-buying-signal/SKILL.md) | One industry, a real signal, hard qualification, three personas, four emails, cohorts |
| [`website-visitor-topics`](gtm/plays/website-visitor-topics/SKILL.md) | Visiting companies → decision maker → a message about their topic, never the visit |
| [`niche-offer-on-linkedin`](gtm/plays/niche-offer-on-linkedin/SKILL.md) | A narrow niche on LinkedIn with a concrete low risk entry offer |

Full list with source names and versions: [`gtm/plays/README.md`](gtm/plays/README.md). Every
play starts at evidence level `hypothesis`; your own measurement decides.

## Some of what is inside

A sample of the rules, each with its evidence in `benchmarks.md`:

- **Narrow beats broad by ~2×.** Playbooks naming ≤ 5 regions reply at roughly twice the rate
  of those naming more.
- **Rebuild the message before adding contacts.** The largest improvements observed come from
  rebuilding the copy on the *same* audience: several times the reply rate, at lower volume.
- **15 cold emails per inbox per day.** Scale by adding inboxes, never by raising volume.
  Thirty inboxes × fifteen = 450 clean sends a day.
- **No links and no tracking in a cold body.** The single largest deliverability lever, and
  the one that feels most like a lost conversion.
- **Validate before import.** 0.4 % versus 7.7 % bounce on identical infrastructure, a factor
  of 19.
- **Five touches, days 1 → 4 → 9 → 16 → 25**, each carrying a new angle. A reply pauses every
  channel.
- **A signal is hot for 3 to 7 days.** After ~28 it is cold, and a late approach does more damage
  than silence.
- **Check your sequence has steps.** A sequence with no steps is one of the most common build
  faults there is: wired, believed live, sending nothing, erroring never.

Platform findings are directional patterns aggregated across all workspaces, reported as
ratios only: no per-customer figures, no campaign volumes, nothing attributable to any
customer. Operator figures come from cegtec's published practice at
[cegtec.net/academy](https://www.cegtec.net/academy?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=academy). Neither is a promise; they are
reference points to argue with.

## Prerequisites

1. A **GTM GOAT workspace**. Sign up for GTM GOAT: [app.cegtec.net/register](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=install).
2. Your **workspace MCP key**, in the app (`https://app.cegtec.net`): **Erweiterungen /
   Extensions → MCP**. Per workspace and secret; treat it like a password.
3. **Node 18+** for the `gtm` CLI.

No workspace yet? The skills are still worth reading: `outbound-playbook`,
`sequences/copy-patterns.md` and `benchmarks.md` are method, not product documentation.

## Install

```
/plugin marketplace add locagoi/gtm-outbound-skills
/plugin install gtm@gtm-plugins
```

Claude Code prompts for your **workspace MCP key** (`workspace_mcp_key`) when the plugin is
enabled. It is stored in secure storage and sent as an `Authorization: Bearer` header to
`https://app.cegtec.net/api/mcp`, never as part of the URL, so it doesn't end up in proxy logs
or shell history. No key is ever hardcoded in this repo.

### Connecting without the plugin

Any MCP client that can send a header works. Keep the key in an environment variable:

```bash
export GTM_MCP_KEY=mcp_...        # your workspace MCP key
claude mcp add --transport http gtm https://app.cegtec.net/api/mcp \
  --header "Authorization: Bearer $GTM_MCP_KEY"
```

Or in a project `.mcp.json` (Claude Code expands `${GTM_MCP_KEY}` from the environment, so the
file holds no secret):

```json
{
  "mcpServers": {
    "gtm": {
      "type": "http",
      "url": "https://app.cegtec.net/api/mcp",
      "headers": { "Authorization": "Bearer ${GTM_MCP_KEY}" }
    }
  }
}
```

Clients that can only send `X-API-Key` may use that header instead.

### Migrating from the key-in-the-URL setup

Earlier versions connected to `https://app.cegtec.net/api/mcp/<your-key>`. **That URL keeps
working**: nothing breaks if you change nothing. Moving to the header is still worth it,
because a key in a URL lands in logs and history.

- **Installed through this plugin:** nothing to do. After the plugin updates, the key you
  already entered is reused and sent as a header. Check with `/mcp` that `gtm` is connected.
- **Added by hand** (`claude mcp add … /api/mcp/<key>` or a `.mcp.json` with the key in the
  URL): remove the old entry and add the header form above.

  ```bash
  claude mcp remove gtm
  export GTM_MCP_KEY=mcp_...
  claude mcp add --transport http gtm https://app.cegtec.net/api/mcp \
    --header "Authorization: Bearer $GTM_MCP_KEY"
  ```
- **Key was ever pasted somewhere public** (a shared config, a screenshot, a ticket):
  regenerate it in the app first. The old key stops working on regeneration.

Then say **"set up gtm"** and your agent runs the `setup` skill, or **"build my first
campaign"** for `gtm-quickstart`.

## The `gtm` CLI

Speaks MCP over HTTP to your workspace endpoint: no SDK, no extra backend.

- **Install:** `npm i -g gtm-goat-cli` (Node 18+). Package `gtm-goat-cli`, command `gtm`.
- **Reference:** `gtm --help`, and `gtm <command> --help` per command.

```bash
gtm whoami                                              # verify the key, spends nothing
gtm tools                                               # the curated core on this workspace
gtm table schema                                        # data model + Wissen assets
gtm column run <table> <column> --mode dry_run          # dry-run cost preview
gtm column run <table> <column> --max-credits 25        # live paid run, hard cap
gtm call <tool> --input '{...}' --json                  # any tool, JSON in/out
```

**On the tool list:** `gtm tools` shows a curated core of ~70 verbs. The rest of the
catalogue is still callable by name; only the listing is trimmed. `find_tools` returns the
names; `gtm call <name>` runs them.

## Guardrails, built in

- **Paid runs need a budget:** a live `ai`/`enrichment` run without `--max-credits` is
  refused; `--mode dry_run` first.
- **No auto-retries:** a re-run is a deliberate act.
- **The enroll column is terminal:** last column, sends only in its own run, `auto_run`
  rejected.
- **Sends pass the gates:** unsubscribe and blacklist checked deny-only, fail closed.
- **Single workspace:** every call is scoped to the workspace behind your key. There is no
  cross-workspace access.

## Layout

```
.claude-plugin/marketplace.json     # marketplace "gtm-plugins" → plugin "gtm"
gtm/
  .claude-plugin/plugin.json        # manifest + MCP server + userConfig (workspace_mcp_key)
  skills/
    setup/SKILL.md                  # connect and validate
    first-campaign/SKILL.md         # ← fastest start: website to sequence draft in ~10 min
    gtm-quickstart/SKILL.md         # ← start here: zero to live campaign
                   intake.md        #   the discovery questions
    outbound-playbook/SKILL.md      # what to build, and why
                     benchmarks.md  #   the numbers behind every rule
    validate-gtm-theses/SKILL.md    # the campaign as a hypothesis test
    draft-gtm-play/SKILL.md         # strategy, asset by asset
    wissen-from-evidence/SKILL.md   # Wissen assets as sourced proposals
    build-gtm-workflow/SKILL.md     # build a play as a table
                      three-table-play.md   # accounts → people → outreach
    sequences/SKILL.md              # the touch plan
             copy-patterns.md       #   per-channel copy structure
    agents-loops-goals/SKILL.md     # goals, agents, and the loops that keep running
    plays/SKILL.md                  # the source + module catalogue, and how to run a play
         local-business-outreach.md · own-post-engagers.md · keyword-signals.md
         job-openings.md · inbound-qualification.md · web-visitor-outreach.md
         lost-deal-reactivation.md · crm-blacklist-sync.md · crm-mining.md
    outbound-playbook/learnings.md  # cross-workspace patterns, each with its confound named
    gtm-operate/SKILL.md            # day-to-day operating
    gtm-handoffs/SKILL.md           # how the pieces connect
    closed-loop/SKILL.md            # ← after launch: the loop and its rules
    health-check/SKILL.md           #   the gauge (read-only)
    sourcing-topup/SKILL.md         #   1 find + enrich
    signal-page/SKILL.md            #   1b signal page, >= 10 companies
    organize-table/SKILL.md         #   1c tidy and split tables
    enroll-outreach/SKILL.md        #   2 enroll
    reply-triage/SKILL.md           #   3 replies
    deliverability/SKILL.md         #   4 inbox placement
    optimize-outreach/SKILL.md      #   5 optimize
    playbook-from-winners/SKILL.md  #   6 the next playbook
    campaign-diagnosis/SKILL.md     # where a live campaign loses, week over week
  modules/<NN-name>.md              # the ten building steps, mirrored from GTM GOAT
  plays/<name>/SKILL.md             # plays composed of modules, mirrored from GTM GOAT
```

## Support

info@cegtec.net · https://app.cegtec.net · [Academy](https://www.cegtec.net/academy?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=footer) ·
[Docs](https://www.cegtec.net/gtm-goat/docs/)
