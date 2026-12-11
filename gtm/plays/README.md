# Plays (mirrored from GTM GOAT)

Each play composes the [modules](../modules/) in a fixed order and adds only its own gates,
parameters and KPI header. The source name and version refer to the play in the GTM GOAT
catalog. The vendor mirrors this folder from the product catalog.

| Play | What it does | Source name | Version |
|---|---|---|---|
| [daily-lead-supply](daily-lead-supply/SKILL.md) | Fill tomorrow's open first contact capacity from the playbooks that work | lead-nachschub | 1 |
| [build-contact-table](build-contact-table/SKILL.md) | Target group to enrolled leads in a fixed order of gates | tabelle-sauber-bauen | 3 |
| [table-doctor](table-doctor/SKILL.md) | Read only diagnosis of an existing table, then repairs on confirmation | tabellen-doktor | 2 |
| [local-businesses-from-maps](local-businesses-from-maps/SKILL.md) | Maps businesses, owner from the imprint, formal email draft | lokale-betriebe-maps | 1 |
| [vertical-email-with-buying-signal](vertical-email-with-buying-signal/SKILL.md) | One industry, a real signal, hard qualification, three personas, cohorts | vertikale-email-mit-kaufsignal | 1 |
| [website-visitor-topics](website-visitor-topics/SKILL.md) | Visiting companies addressed about their topic, never the visit | website-besucher-outreach | 1 |
| [niche-offer-on-linkedin](niche-offer-on-linkedin/SKILL.md) | A narrow niche on LinkedIn with a low risk entry offer | nischen-anbieter-linkedin | 1 |
| [reply-to-meeting-approval](reply-to-meeting-approval/SKILL.md) | Positive reply to deal and meeting draft, a human approves | antwort-zu-termin-freigabe | 1 |
| [positive-reply-plan-deck](positive-reply-plan-deck/SKILL.md) | Positive reply to a lead magnet: one plan deck as a draft in the same thread | positive-leadmagnet-playbook | 1 |
| [own-post-engagers](own-post-engagers/SKILL.md) | Engagers of your own LinkedIn posts: connect, ask, soft CTA in an A/B test | engager-eigene-posts | 1 |
| [post-to-pipeline](post-to-pipeline/SKILL.md) | Reactors to posts on your topic, LinkedIn plus email draft from one sentence | post-to-pipeline | 1 |

## Plays from the GTM GOAT play library

These mirror `get_play` in GTM GOAT. Two of them are the step by step recipe behind a catalog play above and live next to it as `recipe.md`.

| Play | When to use | Composition | Source id |
|---|---|---|---|
| [Design a table: left to right, in stages](design-a-table/SKILL.md) | Whenever a table is created or grows by more than one column. | [04](../modules/04-qualify-companies.md), [06](../modules/06-qualify-and-enrich-contacts.md) | `tabelle_entwerfen` |
| [From target group to running outreach](audience-to-outreach/SKILL.md) | The user wants to win new leads, qualify them and reach out, for example "find fitting companies, check them and build me a LinkedIn sequence". | [03](../modules/03-find-sources.md), [04](../modules/04-qualify-companies.md), [06](../modules/06-qualify-and-enrich-contacts.md), [07](../modules/07-copy-and-sequence.md), [08](../modules/08-enrollment.md) | `lead_list_to_outreach` |
| [Supply that arrives by itself every day](recurring-source/SKILL.md) | The user does not want a one off list but continuous new companies or leads ("new fitting companies every day"): a source that repeats. | [03](../modules/03-find-sources.md) | `recurring_source` |
| [Enrich an existing list](enrich-existing-list/SKILL.md) | The user already has companies or contacts (CSV, export, old list) and wants them filled and scored without new sourcing. | [06](../modules/06-qualify-and-enrich-contacts.md) | `enrich_existing_list` |
| [Connect any external tool and use it in a table or workflow](external-api-to-column/SKILL.md) | The user names an external tool ("use data vendor X for this", "check the emails with validator Y", "create it in our CRM"), whether we know it or not. | [09](../modules/09-reply-handling.md) | `external_api_to_column` |
| [CRM as SOURCE: reactivate the base instead of sourcing new](crm-as-source/SKILL.md) | The user wants meetings from what already sits in the CRM: lost deals, former customers, never contacted accounts. | [01](../modules/01-knowledge-from-customer-data.md), [07](../modules/07-copy-and-sequence.md), [08](../modules/08-enrollment.md) | `crm_bestandsakquise` |
| [CRM as DESTINATION: write results back without duplicates](crm-as-destination/SKILL.md) | The user wants findings and enrichment to land in the CRM: "create the qualified companies as accounts", "write the reply to the contact", "create a deal on interest". | [08](../modules/08-enrollment.md) | `crm_als_ziel` |
| [CRM as TRIGGER: enrich new records automatically](crm-as-trigger/SKILL.md) | The user wants something to happen as soon as a record appears in the CRM: "enrich every new account", "qualify new leads automatically". | [09](../modules/09-reply-handling.md) | `crm_trigger` |
| [Build a contact table cleanly: from source to enrollment](build-contact-table/recipe.md) | A table should turn a target group into contactable people, for example "TARGET_COMPANIES companies in your region with a hiring signal, decision makers with email, enroll them". | [03](../modules/03-find-sources.md), [04](../modules/04-qualify-companies.md), [05](../modules/05-find-and-link-contacts.md), [06](../modules/06-qualify-and-enrich-contacts.md), [08](../modules/08-enrollment.md) | `tabelle_sauber_bauen` |
| [Table doctor: examine an existing table and propose repairs](table-doctor/recipe.md) | A table delivers less than expected, cells stay empty or "skipped", a chain does not run by itself, or a foreign table should be checked before enrollment. | [04](../modules/04-qualify-companies.md), [06](../modules/06-qualify-and-enrich-contacts.md), [08](../modules/08-enrollment.md) | `tabellen_doktor` |
| [call-script-experiment](call-script-experiment/SKILL.md) | Measure which call script books meetings. | [10](../modules/10-measure-and-scale-winners.md) | `anruf_skript_experiment` |
| [thought-leader-engagement](thought-leader-engagement/SKILL.md) | Turn your own reach into meetings, step by step. | [02](../modules/02-playbook-and-workspace-map.md), [03](../modules/03-find-sources.md), [06](../modules/06-qualify-and-enrich-contacts.md), [07](../modules/07-copy-and-sequence.md), [08](../modules/08-enrollment.md) | `thought_leader_engagement` |

Overlaps with the hand written plays in [`skills/plays/`](../skills/plays/SKILL.md):
`local-businesses-from-maps` ↔ [local-business-outreach](../skills/plays/local-business-outreach.md),
`website-visitor-topics` ↔ [web-visitor-outreach](../skills/plays/web-visitor-outreach.md),
`build-contact-table` and `vertical-email-with-buying-signal` ↔ [job-openings](../skills/plays/job-openings.md).

Every play starts at evidence level `hypothesis`. Thresholds are placeholders (`MIN_`, `MAX_`,
`TARGET_`, `EXPECTED_RANGE`): set them from your own data.

Plays here are outreach only. The weekly AI search skill lives in [ai-search-skills](https://github.com/locagoi/ai-search-skills/blob/main/skills/geo-weekly.md) (geo-weekly), the weekly own posts skill in [linkedin-content-skills](https://github.com/locagoi/linkedin-content-skills/blob/main/skills/linkedin-weekly-posts/SKILL.md) (linkedin-weekly-posts).
