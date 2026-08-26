# Lab 08 - Online and Batch Deployment Decision

**WSQ trace:** K9 · A7
**Objective:** Design deployment contracts and verify rollback evidence.

## Scenario

CRM needs real-time churn scores while finance needs a monthly bulk file.

## Deliverable

Online and batch deployment YAML plus traffic and monitoring plan.

## Tools

Managed online endpoints · Batch endpoints · MLflow

## Detailed steps

1. Review MLmodel_signature.json and confirm request/response fields.
   - Save the named artefact under `lab-08-online-and-batch-deployment-decision/evidence/`.
   - Check identity, version, schema or metric before continuing.
2. Complete online_deployment.yml and batch_deployment.yml.
   - Save the named artefact under `lab-08-online-and-batch-deployment-decision/evidence/`.
   - Check identity, version, schema or metric before continuing.
3. Set a 10/90 canary traffic plan and rollback thresholds.
   - Save the named artefact under `lab-08-online-and-batch-deployment-decision/evidence/`.
   - Check identity, version, schema or metric before continuing.
4. Define online test JSON and batch input/output locations.
   - Save the named artefact under `lab-08-online-and-batch-deployment-decision/evidence/`.
   - Check identity, version, schema or metric before continuing.
5. Run verify.py and capture the acceptance report.
   - Save the named artefact under `lab-08-online-and-batch-deployment-decision/evidence/`.
   - Check identity, version, schema or metric before continuing.

## Verify

```bash
cd labs/lab-08-online-and-batch-deployment-decision
python3 solution/verify.py
```

Acceptance: The online path has latency/error rollback thresholds and the batch path persists job output and error evidence.

## Troubleshooting

- 401/403: confirm identity and RBAC; do not hard-code secrets.
- 404: confirm workspace, asset name and version.
- Schema error: validate YAML against the current SDK v2 schema.
- Quota/SKU error: choose the trainer-approved CPU SKU or region.

## Cleanup

Stop compute and delete test endpoints. Ask before deleting shared resources.