---
name: linkedin-weekly-posts
description: "Use when a workspace wants its own LinkedIn posts in its voice every week: ideas from knowledge and resonance, a post with evidence, an approval card per post, measured reactions. Not for engager outreach (own-post-engagers) or other people's profiles."
source: "gtm-goat-catalog/linkedin-weekly-posts"
source_version: 1
owner: platform
main_kpi: "Posts per week with evidence"
efficiency_kpi: "Reactions per post (median of MEASURE_WINDOW_WEEKS weeks against the MEASURE_WINDOW_WEEKS before)"
expected_range: "EXPECTED_RANGE (set from your own baseline)"
min_n: MIN_N
stop_criterion: "reactions per post fall for MAX_FLAT_WEEKS weeks in a row; change angle or format"
evidence_level: hypothesis
params:
  - name: profile
    description: "Your own LinkedIn profile to post under (connected account of the workspace)"
    default: null
  - name: posts_per_week
    description: "How many posts per week are drafted and put up for approval"
    default: TARGET_POSTS_PER_WEEK
  - name: audience
    description: "Who you write for (ICP)"
    default: null
    source: "wissen:icp"
  - name: voice
    description: "Positioning and tone the post sounds like"
    default: null
    source: "wissen:positioning"
  - name: evidence
    description: "Evidence (numbers, cases, quotes) every post rests on"
    default: []
    source: "wissen:proof"
  - name: angles
    description: "Messaging angles topics are drawn from"
    default: []
    source: "wissen:messaging_angle"
  - name: posting_time
    description: "Weekday and time with time zone for the proposal; the workflow template sets it, without a value the next working day in the morning in the workspace time zone"
    default: null
tools: [wissen_asset_list, wissen_asset_get, list_memories, save_memory, linkedin_posts_list, linkedin_post_comments, linkedin_post_draft_list, linkedin_post_draft_create, linkedin_post_draft_update, linkedin_post_draft_get, linkedin_post_schedule]
cost: "Draft and approval card cost no credits; reading your own posts (linkedin_posts_list) is a provider call through the connected account without credits."
kpi: "Posts per week with evidence (target = posts_per_week) and reactions per post (median of the last MEASURE_WINDOW_WEEKS weeks against the MEASURE_WINDOW_WEEKS before)"
steps:
  - id: orient
    title: "Read voice, audience, evidence and lessons of previous weeks"
    tools: [wissen_asset_list, wissen_asset_get, list_memories]
    gate: "An ICP asset AND at least one piece of evidence (proof) or angle exist; if both are missing: warning evidence_gap, posts only on topics with evidence in the knowledge"
    check: "Read audience and voice back in one sentence each and name them in the result"
    on_error: "No knowledge: wissen_asset_list empty, warning evidence_gap in the result, continue with the knowledge that exists"
  - id: resonance
    title: "Read your last posts and their reactions"
    tools: [linkedin_posts_list, linkedin_post_comments, linkedin_post_draft_list]
    gate: "linkedin_posts_list for the profile returns the last posts with reaction_counter; open drafts from linkedin_post_draft_list are known"
    check: "Note the three posts with the most reactions and their topics; no topic of the last MEASURE_WINDOW_WEEKS weeks is repeated"
    on_error: "No connected account: skip resonance (warning account_missing), create drafts anyway"
  - id: ideas
    title: "One idea per post: angle, evidence, hook"
    tools: [wissen_asset_get]
    gate: "Exactly posts_per_week ideas; each names its evidence (asset name) and a hook in one line"
    check: "No idea without evidence; no idea duplicating an open draft"
  - id: write
    title: "Create a draft per idea (dedupe_key per week and idea)"
    tools: [linkedin_post_draft_create, linkedin_post_draft_update]
    gate: "linkedin_post_draft_create returns a post_id per idea; dedupe_key = <iso-week>-<idea>, a repeat run in the same week creates nothing twice"
    check: "Hook in the first line, the evidence is in the text, no invented number"
  - id: approval
    title: "Propose an approval card per draft at posting_time"
    tools: [linkedin_post_schedule, linkedin_post_draft_get]
    gate: "linkedin_post_schedule creates a card per post_id; linkedin_post_draft_get shows approval_card_status"
    check: "No post is scheduled or published without the owner's click"
    on_error: "No connected account: the draft waits, warning account_missing in the result"
  - id: measure
    title: "Measure the previous week and store the lesson"
    tools: [linkedin_post_draft_get, save_memory]
    gate: "For every published post of the previous week impressions (linkedin_post_draft_get) and reactions (list from resonance, no second call) are available; missing values stay null"
    check: "KPI in the result: posts with evidence this week, reactions per post; one lesson (which angle carried) via save_memory"
    on_error: "Values not available: report as a gap, do not estimate"
---

# Weekly LinkedIn posts

Runs natively in GTM GOAT; with any agent via the GTM GOAT MCP. Start: [create a workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=linkedin-weekly-posts), then connect your agent as described in the repo README.

## Composition

This play composes these modules, in order:

- [01-knowledge-from-customer-data](../../modules/01-knowledge-from-customer-data.md)
- [10-measure-and-scale-winners](../../modules/10-measure-and-scale-winners.md)

## Purpose

Once a week `posts_per_week` posts of your own are created in the workspace's voice, each resting on evidence from the knowledge. Publishing happens only through the owner's approval card (account risk); measuring is automatic. The skill is the process behind the weekly LinkedIn posting workflow template.

## Steps

1. **orient**: `wissen_asset_list` (icp, positioning, proof, messaging_angle), details via `wissen_asset_get`; `list_memories` for lessons of previous weeks.
2. **resonance**: `linkedin_posts_list({profile, limit: LIST_LIMIT})` on your own profile: topics and `reaction_counter` of the last posts. For the two strongest posts `linkedin_post_comments({post})` for the wording of the people who reacted. `linkedin_post_draft_list` shows open drafts.
3. **ideas**: per post an angle, a piece of evidence (asset name), a one line hook. Alternate formats: experience with a number, counter thesis, case in three steps, question to the audience.
4. **write**: `linkedin_post_draft_create({text, dedupe_key})`. Hook in line 1, short paragraphs, evidence in the text, a question or a soft close at the end.
5. **approval**: `linkedin_post_schedule({post_id, datetime})` at `posting_time`; this creates the owner card. `linkedin_post_draft_get` reads the status back.
6. **measure**: for last week's posts `linkedin_post_draft_get` (impressions), reactions from the list of step 2; the lesson via `save_memory`.

## Never

- Never post without the owner's approval card; `linkedin_post_schedule` is the only path.
- Never invent or name a number, customer or quote that is not evidence in the knowledge.
- Never pass off other people's content as your own; other people's resonance only supplies topics.

## Example

Acme workspace with ICP "B2B service providers", two proof assets, posts_per_week set.

1. `linkedin_posts_list` shows: posts with an own number got the most reactions.
2. Ideas: "What our cold emails taught us" (proof A), "Why personalisation alone is not enough" (counter thesis, proof B).
3. Two drafts with dedupe_key `YYYY-Www-number` and `YYYY-Www-counterthesis`.
4. Two approval cards for two weekday mornings; the owner approves one and edits the second.
5. Next week: reactions per post in the result, lesson "a number in the hook carries" stored.

## Done when

- posts_per_week drafts with evidence exist, each with an approval card.
- The previous week is measured (impressions, reactions per post) and a lesson stored.

## Evidence

Evidence level: hypothesis. What works for your profile is measured by the KPI above.
