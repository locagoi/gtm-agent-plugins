---
name: thought-leader-engagement
description: "Use when someone posts on LinkedIn and wants to reach the people who react to THEIR posts: who likes and comments, and who of them is a buyer. The row is a PERSON, never their employer. Not for audience search."
source: "gtm-goat-plays/thought_leader_engagement"
source_hash: "7bb5e3bf602a"
owner: platform
main_kpi: "Meetings from engagers of your own posts"
efficiency_kpi: "Credits per enrolled person"
expected_range: "EXPECTED_RANGE (set from your own baseline)"
minimum_n: MIN_N
stop_criterion: "no ICP match among MIN_N engagers; post on a different topic first"
evidence_level: hypothesis
---

# Play: turn your own reach into meetings

Runs natively in GTM GOAT; with any agent via the GTM GOAT MCP (`get_play('thought_leader_engagement')`). Start: [create a workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=thought-leader-engagement), then connect your agent as described in the repo README.

**Use it when** you post on LinkedIn yourself and want to reach the people who react to YOUR posts: "who likes and comments on my posts, and who of them is a customer?". The marker: it is about your OWN profile, not an audience search. A row here is a PERSON, never their employer. The parameterised version with gates and measurement is [own-post-engagers](../own-post-engagers/SKILL.md).

## Composition

This play composes these modules, in order:

- [02-playbook-and-workspace-map](../../modules/02-playbook-and-workspace-map.md)
- [03-find-sources](../../modules/03-find-sources.md)
- [06-qualify-and-enrich-contacts](../../modules/06-qualify-and-enrich-contacts.md)
- [07-copy-and-sequence](../../modules/07-copy-and-sequence.md)
- [08-enrollment](../../modules/08-enrollment.md)

## Steps

1. **Orient before anything is created.** Tools: `get_setup_status`, `workspace_schema_get`, `workspace_capabilities`.
   Table IDs, column keys and connected integrations cannot be guessed. Whoever guesses them creates duplicates or calls a module that is not connected in this workspace. Check: target table (or the decision to create one), connected sources and enrichments and the playbook with its channels are named with real IDs from the answers.
2. **Fast path: install the finished template instead of building step by step.** Tools: `list_templates`, `apply_template`.
   For "connect and start a conversation" the whole recipe exists as a platform template: `apply_template(kind: playbook, slug: eigene-posts-engager-vernetzung)`. It creates table, parked source, classification and sequence and wires them; the sender is your OWN LinkedIn account, everything arrives paused. The following steps apply when the goal differs (for example meetings instead of exchange).
3. **Create the table with `entity_binding: lead`: the person IS the lead.** Tools: `workspace_table_create`.
   The obvious company binding is wrong here: it projects every engager onto their employer and loses everyone whose company has no resolvable website. In this play the human is the target, so the table binds to lead.
4. **Attach the profile source and run it ONCE by hand.** Tools: `workspace_table_add_source`, `list_runs`.
   The source reads the profile's own posts and turns every reactor into a row. The first run is the acceptance test: only the row count proves that profile and posts are reachable. The number of marked posts matters: only marked posts are skipped next time, otherwise every run fetches the same newest posts again.
5. **Set the schedule so new posts follow on their own.** Tools: `workspace_table_schedule_source`.
   Only after the source is proven. The schedule fetches posts not yet seen per run, so the history comes in step by step instead of burning the quota in one run.
6. **Use the signal: whoever reacts to YOUR post announces themselves.** Tools: `create_workflow`, `list_workflows`.
   If the source watches a profile that belongs to a connected LinkedIn account of the workspace, every engager of a fresh post (at most MAX_POST_AGE_DAYS old) also becomes a signal `linkedin_post_engagement_on_ours`: heat on the lead and the event `lead_signal_recorded`. Inside the table nothing more is needed, the row is already there. For a reaction OUTSIDE the table (for example a feed card "reply and connect" when an ICP match comments) a workflow listens to `lead_signal_recorded` with the filter `{signal_type: linkedin_post_engagement_on_ours}`. Someone else's profile (a competitor) creates NO signal, because it is not our post.
7. **Qualify, then derive a SCALAR gate column.** Tools: `workspace_table_add_column`, `workspace_table_run_column`.
   The qualification returns JSON. A gate on it via contains NEVER matches: the condition check discards complex values. So a formula column extracts the field as "true" or "false", and every following column gates on it with equals.
8. **Hook and salutation before the copy, in this order.** Tools: `workspace_table_add_column`, `workspace_table_dependencies`.
   The copy needs both as input. If it runs first, messages without context and with the wrong salutation result. The dependency must be visible through the column keys, otherwise the order only holds by chance.
9. **Create the sequence, and the enroll column as the LAST column.** Tools: `create_sequence`, `update_sequence`, `workspace_table_add_column`.
   The enroll column is the only point where data becomes sending. It goes at the end, gated on the gate column, and stays without auto_run as long as the user has not seen the copy. Right after creating it, `update_sequence` sets `release_mode: 'manual'`: new enrollments then arrive paused.
10. **Have every enrollment approved before an invitation goes out.** Tools: `preview_sequence_for_lead`, `release_sequence_leads`.
    Engagers did not give their data to us, they left it publicly under a post, and an invitation cannot be taken back from here. With release_mode manual every enrollment waits until a human approves it with `release_sequence_leads`. Show the copy per lead with `preview_sequence_for_lead` first.

## Guardrails

- Your own posts carry many times the reactions of an outside search: the row count per run is the cost driver. Every paid run needs `max_credits`, and before the first live run the qualification gets a dry run.
- The post belongs to the AUTHOR, not to the reactor. Only the engager's OWN comment is their statement; no honest personalisation can be derived from a bare like, every attempt ends in flattery. What carries is the bridge from role to topic.
- Internal labels (source label, topic names, module names) must NEVER enter the copy context. They would land verbatim in the message to the buyer.
- LinkedIn invitations have a hard character limit and models do not count: set a target clearly below MAX_INVITE_CHARS, or the text is cut mid word.
- A post that exceeds the engager cap still counts as processed: its surplus reactors are lost for good. Set the cap BEFORE a history run, based on the real reach per post.
- The cascade only partly continues after a column run. For full coverage run every following column explicitly and check the row count: a green run is no acceptance, the NUMBER is.
