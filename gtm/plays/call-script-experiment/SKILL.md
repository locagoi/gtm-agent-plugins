---
name: call-script-experiment
description: "Use when you call leads and want to know which call script books meetings, or only want to count the call funnel. Not for email or LinkedIn copy tests."
source: "gtm-goat-plays/anruf_skript_experiment"
source_hash: "6e03c28b6485"
owner: platform
main_kpi: "Meetings per reached call per script variant"
efficiency_kpi: "Calls needed per decision"
expected_range: "EXPECTED_RANGE (set from your own baseline)"
minimum_n: MIN_N
stop_criterion: "the disposition rate stays below MIN_DISPOSITION_RATE, or the sample size is not reachable within MAX_EXPERIMENT_WEEKS"
evidence_level: hypothesis
---

# Play: measure call scripts, which one books meetings

Runs natively in GTM GOAT; with any agent via the GTM GOAT MCP (`get_play('anruf_skript_experiment')`). Start: [create a workspace](https://app.cegtec.net/register?utm_source=github&utm_medium=repo&utm_campaign=gtm-outbound-skills&utm_content=call-script-experiment), then connect your agent as described in the repo README.

**Use it when** you call leads (warm calls, hot calls, call cards) and want to know which script works: "which opener brings more meetings", "a feedback loop for the calls". Also when you only want to count the call funnel (calls, reached, interest, meeting).

## Composition

This play composes these modules, in order:

- [10-measure-and-scale-winners](../../modules/10-measure-and-scale-winners.md)

## Steps

1. **Measure the funnel first, then pick an experiment.** Tools: `call_funnel`.
   Without volume every experiment is noise. `call_funnel` shows calls per week and the reach rate; from that follows how long a comparison takes (`call_experiment_stats` names the required sample size). With few calls per week test the opener first (stage reached or interest): meetings are too rare to decide in months.
2. **Create exactly ONE building block in two fixed variants, and fix the plan up front.** Tools: `call_script_variant_upsert`, `call_script_variants_list`, `call_experiment_plan`.
   Scripts generated per lead are not comparable. Comparable is a fixed text block (opener, trigger reference, offer) with `{{slot}}` placeholders; the lead values come separately as arguments. Every additional variant multiplies the calls needed. The plan (stage, base rate, effect) is set before the first call and frozen afterwards: a sample size that moves with the data is not one.
3. **Create every call through `call_assign`, with the signal type as a stratum.** Tools: `call_assign`.
   `call_assign` assigns the variant at random and balanced per stratum (otherwise the comparison measures the signal type instead of the script), keeps it per person and returns the one click outcome link. The link belongs in the task the call is made from.
4. **Log the outcome after every call: one tap.** Tools: `call_log_outcome`, `call_attempts_open`, `call_mark_not_called`.
   No disposition, no evaluation. The human taps in the outcome link; agents use `call_log_outcome`. Meetings booked within ATTRIBUTION_DAYS after a reached call are attributed by the evaluation itself. Tasks for which the CRM knows no outbound call within NOT_CALLED_DAYS are marked "not called", counted separately, not as a forgotten tap.
5. **Evaluate, and take "not decidable" seriously.** Tools: `call_experiment_stats`.
   The verdict works or does not work exists only once the sample size per variant is reached. An early significant interim result is a tendency, not a decision. Warnings (disposition rate below MIN_DISPOSITION_RATE, unequal strata, changed template) come before any number.

## Guardrails

- One experiment = one building block. A changed template is a new experiment, not an update.
- No decision before the sample size; no statement about signal types from the funnel (not randomly assigned).
- Whoever taps the outcome does not see the variant name, or the expectation colours the disposition.

## Evidence level

hypothesis: no effect numbers are published here. Your own experiment decides.
