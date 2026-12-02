---
name: google-play-listing-experiments
description: Plan and interpret Google Play store listing experiments, including hypotheses, confidence levels, minimum detectable effect, traffic constraints, and an experiment log. Use when an existing Android listing needs a conversion test or a Play Console result needs interpretation.
---

# Google Play Listing Experiments

Turn a listing question into a test with a decision rule. For listing copy and assets, see [Google Play ASO & SEO](../google-play-aso/SKILL.md). This skill plans tests and drafts recommendations; it does not itself authorize publishing changes.

## Gather the inputs

Record the app, listing, language, eligible traffic, baseline conversion, business goal, and asset under consideration. Use the same reporting window and audience for the baseline and traffic estimate. If data is unavailable, leave it unknown and use the Console's estimate once configured.

Choose a conversion question, such as whether a clearer first screenshot helps people understand the app. A listing experiment does not establish a search-ranking effect, retention improvement, or revenue lift unless those outcomes are separately measured.

## Write the plan before starting

1. **Hypothesis:** State the change, the expected outcome, and why it should help.
2. **Audience:** Specify the listing and language. A language audience is not automatically a country audience.
3. **Primary outcome:** Record the target metric offered by the Console and its definition. Current choices include unique-user install, open, and pre-registration clicks. Do not silently substitute visitor conversion for the selected metric.
4. **Variant:** Prefer one clearly different asset and one challenger. If several assets form one concept, test the bundle deliberately and accept that the result cannot isolate each asset's effect.
5. **Sensitivity:** Choose a meaningful effect and confidence level before seeing results.
6. **Stopping plan:** Record the Console's sample and duration estimates, a minimum full-week window, and a practical maximum duration. Define what to do if no decision is possible by then.

Google's [setup guide](https://support.google.com/googleplay/android-developer/answer/12053285?hl=en) distinguishes default graphics from localized text/graphics experiments. Localized graphics can exclude users from a default graphics test. Check eligibility, audience allocation, available variants, and simultaneous-test limits there when configuring. Custom listings also support experiments; verify that the intended listing is eligible.

## Set confidence and effect size correctly

**Confidence level** describes the long-run coverage of a confidence-interval procedure under its assumptions. It is not the probability that this particular variant is better. A 90% level does not mean one in ten experiments will report a false winner. Higher confidence generally requires more evidence; choose based on the cost of a wrong decision and use the options the Console actually offers.

**Minimum detectable effect (MDE)** sets the sensitivity of the test. Smaller effects need more data. Record whether the setting is relative or absolute as shown in the Console; these are different quantities. With a 25% baseline, a 10% relative lift means 27.5% conversion, a gain of 2.5 percentage points. These numbers illustrate units, not an expected result.

**Confidence intervals** express uncertainty. Read the interval together with the Console's MDE-aware verdict. An interval crossing zero is inconclusive about the direction of a relative lift. A positive estimate alone does not establish a useful win, and failing to find a difference does not prove the variants identical.

## Run and decide

Google recommends [at least a week](https://google.play/business/store-listing-experiments/) to include weekday and weekend patterns. Seven days does not guarantee sufficient data or statistical significance.

Keep the listing and acquisition plan steady where practical. Record releases, promotions, featuring, outages, and traffic changes. If an event changes the audience or invalidates the comparison, document it and decide whether to restart rather than hide it.

Monitor delivery and errors during the run. Do not change the metric, confidence level, MDE, or stopping rule after a favorable result appears. Repeatedly checking a fixed-horizon interval and stopping on a lucky reading can increase false positives; several stable-looking days do not fix that problem. Use the Console's completion guidance with the prewritten plan, rather than inventing an early-stopping rule.

| Outcome | Decision |
| --- | --- |
| Console recommends a variant | Check the planned window, effect, uncertainty, and disruptions before recommending application |
| Current listing wins | Keep it and record what the challenger failed to improve |
| Draw | Use practical considerations; do not label the preferred design a proven conversion improvement |
| More data needed | Continue within the plan, or stop as inconclusive at the duration limit |

Save the actual result, interval, counts, and settings. After an approved rollout, monitor conversion and downstream outcomes for a chosen window, for example two weeks. That before/after check can catch regressions, but traffic mix and seasonality prevent it from being an independent causal confirmation.

## When traffic is low

Do not use a universal visitor-count cutoff. Feasibility depends on the baseline, allocation, metric, effect size, and confidence level.

- Use the Console's duration estimate before committing to the test.
- Prefer one challenger and a substantial concept change to many subtle variants.
- Accept a **larger MDE** only if a larger improvement is the decision you care about; it trades sensitivity for feasibility.
- If choosing lower confidence is justified for a reversible decision, do so before the run and record the greater uncertainty. Do not lower it to rescue a disappointing result.
- If the required traffic is unrealistic, improve acquisition or make an informed design choice and label it untested. Before/after observations are weaker evidence.

Check the audiences of concurrent experiments and avoid overlapping interventions that prevent interpretation. Do not transfer a result to another language or listing without evidence.

## Example

A habit tracker has 400 eligible listing visitors per week and an observed 25% conversion rate. Both figures are illustrative.

Propose a first screenshot that shows the habit check-in instead of a feature list. Write why it may clarify the product. Configure one challenger and the relevant target metric, then inspect the Console's estimate. If the proposed sensitivity implies months of collection beyond the available window, revise the plan before launch or choose not to experiment. Do not promise a winner from the weekly visitor count.

## Experiment log

```text
App / listing / language:
Hypothesis and reason:
Control and variant asset links:
Target metric and definition:
Baseline and eligible traffic, with reporting window:
Confidence / MDE and units / audience allocation:
Console sample and duration estimates:
Minimum window / maximum duration / stopping rule:
Start and end dates:
Disruptions or concurrent changes:
Console verdict / effect / interval / counts:
Decision and rationale:
Rollout date, if approved:
Follow-up window and observed outcomes:
What remains uncertain / next question:
```

## References

Official product guidance checked 2026-12-02. Statistical explanations and planning advice above are general experiment-design guidance, not guarantees about Google's internal estimator.

- [Play Console: experiment setup, settings, audiences, and results](https://support.google.com/googleplay/android-developer/answer/12053285?hl=en)
- [Google Play: experiment best practices](https://google.play/business/store-listing-experiments/)

Last reviewed: 2026-12-02
