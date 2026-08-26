# Lab 06 - Command Job and Reusable Component

**WSQ trace:** K6 · A5
**Objective:** Package training as an immutable job and typed component.

## Scenario

A notebook must become a repeatable managed training unit.

## Deliverable

Command-job YAML and component YAML with typed inputs and outputs.

## Tools

Azure ML CLI v2 · YAML · Python

## Detailed steps

1. Review train.py and identify every value that must become a job input.
   - Save the named artefact under `lab-06-command-job-and-reusable-component/evidence/`.
   - Check identity, version, schema or metric before continuing.
2. Complete command_job.yml with code, command, environment, compute, inputs and outputs.
   - Save the named artefact under `lab-06-command-job-and-reusable-component/evidence/`.
   - Check identity, version, schema or metric before continuing.
3. Wrap the command as train_component.yml with typed ports.
   - Save the named artefact under `lab-06-command-job-and-reusable-component/evidence/`.
   - Check identity, version, schema or metric before continuing.
4. Validate both YAML files with verify.py.
   - Save the named artefact under `lab-06-command-job-and-reusable-component/evidence/`.
   - Check identity, version, schema or metric before continuing.
5. Record the expected job log and output artefact locations.
   - Save the named artefact under `lab-06-command-job-and-reusable-component/evidence/`.
   - Check identity, version, schema or metric before continuing.

## Verify

```bash
cd labs/lab-06-command-job-and-reusable-component
python3 solution/verify.py
```

Acceptance: No local absolute path or unpinned environment remains; component ports match the command arguments.

## Troubleshooting

- 401/403: confirm identity and RBAC; do not hard-code secrets.
- 404: confirm workspace, asset name and version.
- Schema error: validate YAML against the current SDK v2 schema.
- Quota/SKU error: choose the trainer-approved CPU SKU or region.

## Cleanup

Stop compute and delete test endpoints. Ask before deleting shared resources.