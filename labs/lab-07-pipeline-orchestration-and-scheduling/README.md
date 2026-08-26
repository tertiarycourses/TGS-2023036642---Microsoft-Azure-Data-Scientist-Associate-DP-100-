# Lab 07 - Pipeline Orchestration and Scheduling

**WSQ trace:** K7-K8 · A5-A6
**Objective:** Connect components into a traceable, schedulable pipeline.

## Scenario

Preparation, training, evaluation and registration must run without notebook state.

## Deliverable

Pipeline graph, data contracts and schedule policy.

## Tools

Azure ML pipelines · SDK v2 · YAML

## Detailed steps

1. Complete pipeline.yml by wiring prepared_data into the training component.
   - Save the named artefact under `lab-07-pipeline-orchestration-and-scheduling/evidence/`.
   - Check identity, version, schema or metric before continuing.
2. Pass the trained model and evaluation data to the evaluation component.
   - Save the named artefact under `lab-07-pipeline-orchestration-and-scheduling/evidence/`.
   - Check identity, version, schema or metric before continuing.
3. Define a metric gate before registration.
   - Save the named artefact under `lab-07-pipeline-orchestration-and-scheduling/evidence/`.
   - Check identity, version, schema or metric before continuing.
4. Create schedule.json with recurrence, input version, owner and failure notification.
   - Save the named artefact under `lab-07-pipeline-orchestration-and-scheduling/evidence/`.
   - Check identity, version, schema or metric before continuing.
5. Run verify.py and store the generated graph summary.
   - Save the named artefact under `lab-07-pipeline-orchestration-and-scheduling/evidence/`.
   - Check identity, version, schema or metric before continuing.

## Verify

```bash
cd labs/lab-07-pipeline-orchestration-and-scheduling
python3 solution/verify.py
```

Acceptance: Every edge connects compatible ports and registration is downstream of an explicit metric gate.

## Troubleshooting

- 401/403: confirm identity and RBAC; do not hard-code secrets.
- 404: confirm workspace, asset name and version.
- Schema error: validate YAML against the current SDK v2 schema.
- Quota/SKU error: choose the trainer-approved CPU SKU or region.

## Cleanup

Stop compute and delete test endpoints. Ask before deleting shared resources.