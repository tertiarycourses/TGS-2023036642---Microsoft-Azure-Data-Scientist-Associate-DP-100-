# Lab 04 - Notebook Experiment Tracking with MLflow

**WSQ trace:** K5-K6 · A4
**Objective:** Track a reproducible custom training experiment.

## Scenario

The baseline needs a custom logistic-regression experiment with traceable evidence.

## Deliverable

Runnable local experiment, MLflow metrics and model artefact.

## Tools

Python · scikit-learn · MLflow

## Detailed steps

1. Create a virtual environment and install packages from requirements.txt.
   - Save the named artefact under `lab-04-notebook-experiment-tracking-with-mlflow/evidence/`.
   - Check identity, version, schema or metric before continuing.
2. Run starter/train.py and inspect the missing logging calls.
   - Save the named artefact under `lab-04-notebook-experiment-tracking-with-mlflow/evidence/`.
   - Check identity, version, schema or metric before continuing.
3. Complete the MLflow parameter, metric and artefact logging.
   - Save the named artefact under `lab-04-notebook-experiment-tracking-with-mlflow/evidence/`.
   - Check identity, version, schema or metric before continuing.
4. Run the solution and open the local MLflow UI.
   - Save the named artefact under `lab-04-notebook-experiment-tracking-with-mlflow/evidence/`.
   - Check identity, version, schema or metric before continuing.
5. Save the run ID and metrics to evidence/run-summary.txt.
   - Save the named artefact under `lab-04-notebook-experiment-tracking-with-mlflow/evidence/`.
   - Check identity, version, schema or metric before continuing.

## Verify

```bash
cd labs/lab-04-notebook-experiment-tracking-with-mlflow
python3 solution/verify.py
```

Acceptance: A run contains C, train/test row counts, accuracy, recall, F1 and the serialized model.

## Troubleshooting

- 401/403: confirm identity and RBAC; do not hard-code secrets.
- 404: confirm workspace, asset name and version.
- Schema error: validate YAML against the current SDK v2 schema.
- Quota/SKU error: choose the trainer-approved CPU SKU or region.

## Cleanup

Stop compute and delete test endpoints. Ask before deleting shared resources.