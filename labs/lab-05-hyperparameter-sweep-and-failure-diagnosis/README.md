# Lab 05 - Hyperparameter Sweep and Failure Diagnosis

**WSQ trace:** K7 · A4
**Objective:** Design a bounded sweep and diagnose failed trials.

## Scenario

Training capacity is limited to twelve trials and poor runs must stop early.

## Deliverable

Sweep YAML, trial budget calculation and failure triage.

## Tools

Azure ML sweep jobs · YAML · Python

## Detailed steps

1. Complete sweep_job.yml with choice and loguniform search parameters.
   - Save the named artefact under `lab-05-hyperparameter-sweep-and-failure-diagnosis/evidence/`.
   - Check identity, version, schema or metric before continuing.
2. Set max_total_trials, max_concurrent_trials and the primary metric goal.
   - Save the named artefact under `lab-05-hyperparameter-sweep-and-failure-diagnosis/evidence/`.
   - Check identity, version, schema or metric before continuing.
3. Configure BanditPolicy with evaluation interval, slack factor and delay.
   - Save the named artefact under `lab-05-hyperparameter-sweep-and-failure-diagnosis/evidence/`.
   - Check identity, version, schema or metric before continuing.
4. Classify the supplied failure logs as data, environment, argument, quota or permission failures.
   - Save the named artefact under `lab-05-hyperparameter-sweep-and-failure-diagnosis/evidence/`.
   - Check identity, version, schema or metric before continuing.
5. Run verify.py and save the decision table.
   - Save the named artefact under `lab-05-hyperparameter-sweep-and-failure-diagnosis/evidence/`.
   - Check identity, version, schema or metric before continuing.

## Verify

```bash
cd labs/lab-05-hyperparameter-sweep-and-failure-diagnosis
python3 solution/verify.py
```

Acceptance: The sweep stays within twelve trials and every failure has a diagnostic owner/action.

## Troubleshooting

- 401/403: confirm identity and RBAC; do not hard-code secrets.
- 404: confirm workspace, asset name and version.
- Schema error: validate YAML against the current SDK v2 schema.
- Quota/SKU error: choose the trainer-approved CPU SKU or region.

## Cleanup

Stop compute and delete test endpoints. Ask before deleting shared resources.