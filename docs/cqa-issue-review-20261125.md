# EHR compositional QA and documentation issue review

Status: 30/36 fresh scored evaluations completed; Sonnet-5.5 quota-blocked. Trajectory review is pending. Results below are preliminary.

## Changes

- Issue [#80](https://github.com/microsoft/HealthAgentBench/issues/80): remove test item `kdigo_stages__variant_2` (stay 37323533), whose gold depends on a superseded creatinine rule, from combined and derived inputs, submission templates, and answer keys. Combined now has 50 questions; derived has 6. Retained gold answers are unchanged.
- Issue [#79](https://github.com/microsoft/HealthAgentBench/issues/79): use “What is the maximum KDIGO AKI stage based on creatinine criteria for this patient?” for `kdigo_stages__variant_1`, including its 20 shared training examples. Remove the conflicting blanket ICU-only aggregation description.
- Correct task metadata to reflect the existing shared 1,020 training examples.
- Issue [#81](https://github.com/microsoft/HealthAgentBench/issues/81): remove nonexistent generator paths and unpublished authoring-code hash references, retain source/data/label hashes and survival baseline values/algorithm settings, correct the CT derivation path, and remove the nonexistent package pattern. Remove broken links from task READMEs and correct task/workspace README question and training-template counts. Remove the missing egress-probe script reference from the review checklist while retaining the requirement to verify egress restrictions.

## Reference and comparison method

Reference: the six-model, 75-task hero chart, with selected trials from the paper's `figures/results_v2/trial_metrics.json`.
Reference metrics SHA-256: `007069f154743bb4a4880996ac4a5da23483b7dc84956f2ebbc581c1ff86ebec`.

Rerun all six CQA tasks for GPT-5.6-sol, GPT-6-astra, GPT-6-sol, Opus-5, Opus-5.5, and Sonnet-5.5. All six share the revised training text. Use native Harbor, one scored attempt, xhigh reasoning, disabled web tools, API-only agent egress, and a separate network-isolated verifier. Retry infrastructure or quota interruptions only; retain completed scored failures and agent timeouts. Review trajectories under `task_checks.md`.

Compare question accuracy and binary task success. For the overall hero-chart comparison, hold the other 69 outcomes fixed: new overall passes = old overall passes - old CQA passes + new CQA passes. A new stochastic run does not isolate the causal effect of wording; CLI/model service changes can also affect results. Leave the top-level README and published chart unchanged.

## Removing the disputed item from existing submissions only

The following is a deterministic rescoring of existing outputs, **not new model runs**. It removes only the disputed item; changing wording cannot alter an existing answer. All other scoring is held fixed.

| Model | Original CQA passes | Rescored CQA passes | Original suite passes | Rescored suite passes |
|---|---:|---:|---:|---:|
| Codex GPT-5.6-sol | 0/6 | 0/6 | 26/75 | 26/75 |
| Codex GPT-6 Astra | 2/6 | 3/6 | 38/75 | 39/75 |
| Codex GPT-6-sol | 0/6 | 0/6 | 31/75 | 31/75 |
| Claude Code Opus 5 | 3/6 | 3/6 | 24/75 | 24/75 |
| Claude Code Opus 5.5 | 6/6 | 6/6 | 43/75 | 43/75 |
| Claude Code Sonnet 5.5 | 5/6 | 6/6 | 38/75 | 39/75 |

## Validation and scope limits

All six existing evaluator test suites passed. Added consistency checks verify exact task partitions, matching submission/key IDs, shared training, metadata counts, patient-disjoint splits, question removal, and the revised KDIGO wording.

The shared training retains 51 historical templates (1,020 examples), even though test now contains 50 templates. This change removes the specified test question rather than regenerating training labels. Issue #80 additionally identifies two training labels for stay 33083787 that differ under the corrected rule; those labels are unchanged. Removing the disputed test item does not resolve those training-label caveats.

Two initial sanity jobs were cancelled during Docker build before agent execution after discovering stale agent-facing workspace README counts. They are excluded from scored attempts and preserved as cancelled setup records. Fresh sanity runs use corrected task instructions and counts.

## Fresh reruns

Five models completed all six tasks. Sonnet-5.5 encountered `ApiRateLimitError` reporting the organization monthly spend limit, including after infrastructure/quota retry rounds. These interrupted attempts are excluded from scored outcomes. No replacement account or paid fallback was used.

| Model | Original CQA passes | Fresh CQA passes | Original suite passes | Suite with fresh CQA outcomes |
|---|---:|---:|---:|---:|
| Codex GPT-5.6-sol | 0/6 | 0/6 | 26/75 | 26/75 |
| Codex GPT-6 Astra | 2/6 | 5/6 | 38/75 | 41/75 |
| Codex GPT-6-sol | 0/6 | 1/6 | 31/75 | 32/75 |
| Claude Code Opus 5 | 3/6 | 1/6 | 24/75 | 22/75 |
| Claude Code Opus 5.5 | 6/6 | 5/6 | 43/75 | 42/75 |
| Claude Code Sonnet 5.5 | 5/6 | Pending (quota) | 38/75 | Pending |

These are preliminary verifier outcomes, not yet trajectory-audited. The suite comparison holds the other 69 original outcomes fixed; it is not a fresh 75-task run. Per-task results are in `cqa-issue-results-20261125.json`. Completed scored failures have been preserved. Sonnet completion and the trajectory audit remain necessary before final review.

