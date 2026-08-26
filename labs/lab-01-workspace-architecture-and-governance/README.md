# Lab 01 - Workspace Architecture and Governance

**WSQ trace:** K1 · A1
**Objective:** Map Azure ML workspace boundaries and apply least-privilege controls.

## Scenario

A retail analytics team needs a governed workspace for churn modelling.

## Deliverable

A resource map, RBAC matrix and cost-control checklist.

## Tools

Azure portal · Azure ML studio · diagrams.net

## Detailed steps

1. Open Azure ML studio and select the correct directory, subscription and workspace.
   - Save the named artefact under `lab-01-workspace-architecture-and-governance/evidence/`.
   - Check identity, version, schema or metric before continuing.
2. Record the resource group, region, storage account, key vault, application insights and container registry.
   - Save the named artefact under `lab-01-workspace-architecture-and-governance/evidence/`.
   - Check identity, version, schema or metric before continuing.
3. Create a responsibility matrix for Reader, Data Scientist and deployment approver personas.
   - Save the named artefact under `lab-01-workspace-architecture-and-governance/evidence/`.
   - Check identity, version, schema or metric before continuing.
4. Add tags for owner, cost centre, data classification and cleanup date.
   - Save the named artefact under `lab-01-workspace-architecture-and-governance/evidence/`.
   - Check identity, version, schema or metric before continuing.
5. Export a workspace architecture diagram and save it in the evidence folder.
   - Save the named artefact under `lab-01-workspace-architecture-and-governance/evidence/`.
   - Check identity, version, schema or metric before continuing.

## Verify

```bash
cd labs/lab-01-workspace-architecture-and-governance
python3 solution/verify.py
```

Acceptance: Evidence includes one resource map, one role matrix and explicit scale-to-zero/delete controls.

## Troubleshooting

- 401/403: confirm identity and RBAC; do not hard-code secrets.
- 404: confirm workspace, asset name and version.
- Schema error: validate YAML against the current SDK v2 schema.
- Quota/SKU error: choose the trainer-approved CPU SKU or region.

## Cleanup

Stop compute and delete test endpoints. Ask before deleting shared resources.