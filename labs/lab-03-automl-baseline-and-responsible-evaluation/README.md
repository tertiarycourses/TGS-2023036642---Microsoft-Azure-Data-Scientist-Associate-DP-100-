# Lab 03 - AutoML Baseline and Responsible Evaluation

**WSQ trace:** K4 · A3
**Objective:** Configure an AutoML baseline and evaluate errors by business impact.

## Scenario

A churn team needs a baseline that protects recall for high-value customers.

## Deliverable

AutoML configuration, metric decision and responsible-AI review.

## Tools

Azure ML AutoML · Python · CSV

## Detailed steps

1. Review sample_churn.csv and identify the target and potential leakage columns.
   - Save the named artefact under `lab-03-automl-baseline-and-responsible-evaluation/evidence/`.
   - Check identity, version, schema or metric before continuing.
2. Complete automl_job.yml with classification task, primary metric and compute budget.
   - Save the named artefact under `lab-03-automl-baseline-and-responsible-evaluation/evidence/`.
   - Check identity, version, schema or metric before continuing.
3. Calculate precision, recall and F1 from the supplied confusion matrix.
   - Save the named artefact under `lab-03-automl-baseline-and-responsible-evaluation/evidence/`.
   - Check identity, version, schema or metric before continuing.
4. Document cohort risks for region and customer value.
   - Save the named artefact under `lab-03-automl-baseline-and-responsible-evaluation/evidence/`.
   - Check identity, version, schema or metric before continuing.
5. Record an approval decision with a minimum recall threshold.
   - Save the named artefact under `lab-03-automl-baseline-and-responsible-evaluation/evidence/`.
   - Check identity, version, schema or metric before continuing.

## Verify

```bash
cd labs/lab-03-automl-baseline-and-responsible-evaluation
python3 solution/verify.py
```

Acceptance: The decision cites both model metrics and a cohort/business-risk threshold.

## Troubleshooting

- 401/403: confirm identity and RBAC; do not hard-code secrets.
- 404: confirm workspace, asset name and version.
- Schema error: validate YAML against the current SDK v2 schema.
- Quota/SKU error: choose the trainer-approved CPU SKU or region.

## Cleanup

Stop compute and delete test endpoints. Ask before deleting shared resources.