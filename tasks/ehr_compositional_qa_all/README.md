# `ehr_compositional_qa_all`

The full **EHR Compositional QA** benchmark as a single task: all 51 questions
(12 MIMIC-IV concepts, 51 question variants) that the five question-type tasks partition.
Use it for a whole-benchmark pass/fail; use the per-type tasks for diagnosis.

**Training:** `train.json` holds 1020 labeled examples, twenty per question variant.
Test patients never appear in `train.json` (patient-disjoint split). Questions can involve
missing data: a score input that was never measured (scored by the reference convention) or
a quantity that does not exist for the patient (expected answer `"not_applicable"`). Every
missing-data pattern used in a test question appears in at least three training examples of
the same question variant.

**Pass condition:** all **51/51** answers correct in a valid submission.
Integer-valued answers must be within 0.5 (strictly); continuous answers within
`max(1% of |gt_answer|, 0.001)`; a `"not_applicable"` answer must match exactly. Each question
carries its `tolerance` in the answer key.
The verifier reports diagnostic accuracy separately from the binary reward.

Data: public MIMIC-IV-demo v2.2, downloaded by a bootstrap service at runtime; no dataset
credentials required. The database contains raw hospital/ICU tables only.

## Run

```bash
uv run harbor run --path tasks/ehr_compositional_qa_all \
  --agent codex --model gpt-6-astra --agent-kwarg reasoning_effort=xhigh \
  --n-attempts 1 --n-concurrent 1
```

Run the whole category with `uv run harbor run -p tasks --include-task-name 'ehr_compositional_qa_*' -a <agent> -m <model>`.

## Bootstrap and label isolation

Harbor starts a one-shot `bootstrap` service before `main`. Bootstrap downloads
the public demo on first use, builds a raw-only DuckDB, and stages it into a named
volume. A shared host cache under `assets/ehr_compositional_qa/` avoids repeated
downloads; only bootstrap can access that cache. Main mounts the raw-data volume
read-only and cannot access bootstrap files or any test labels.

Grading uses Harbor's `environment_mode = "separate"`: a dedicated verifier image
built from `tests/` contains the answer key. Harbor transfers the submission into
that container after the agent finishes. It never uploads `/tests` or the answer
key into main. The verifier has no internet access and no shared task-data volume.
Verifier metrics omit expected answer values so shared logs do not disclose gold
labels.

## AKI/KDIGO label provenance

AKI/KDIGO labels use the corrected creatinine rule from
[MIT-LCP/mimic-code commit e3e0310](https://github.com/MIT-LCP/mimic-code/tree/e3e0310d9ad49dfba7947f630a55e4c7fdfa68f2),
including the stage-3 correction in MIT-LCP/mimic-code#2016. Regeneration on
MIMIC-IV-demo v2.2 changes the test answer for `kdigo_stages__variant_2`
(stay 37323533) from 1 to 3 and two shared training labels for stay 33083787:
`aki` variant 2 from 0 to 2, and variant 4 from 0 to 1. The other 144
AKI/KDIGO labels are unchanged. Existing question-specific time windows and
the missing-urine-output convention are preserved. These are implementation-based
labels; the correction does not exclude ESRD/dialysis patients.
