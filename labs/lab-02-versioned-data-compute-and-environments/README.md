# Lab 02 - Versioned Data, Compute and Environments

**WSQ trace:** K2-K3 · A2
**Objective:** Create reproducible data and runtime contracts.

## Scenario

The same training job must run consistently across development and managed compute.

## Deliverable

Data asset YAML, environment YAML and compute decision record.

## Tools

Azure ML SDK v2 · YAML · Python

## Detailed steps

1. Inspect starter/data_contract.json and confirm the target, feature types and privacy classification.
   - Save the named artefact under `lab-02-versioned-data-compute-and-environments/evidence/`.
   - Check identity, version, schema or metric before continuing.
2. Complete data_asset.yml with a versioned uri_file or uri_folder path.
   - Save the named artefact under `lab-02-versioned-data-compute-and-environments/evidence/`.
   - Check identity, version, schema or metric before continuing.
3. Complete environment.yml with a pinned base image and Conda dependencies.
   - Save the named artefact under `lab-02-versioned-data-compute-and-environments/evidence/`.
   - Check identity, version, schema or metric before continuing.
4. Use compute_matrix.csv to justify compute instance, cluster or serverless compute.
   - Save the named artefact under `lab-02-versioned-data-compute-and-environments/evidence/`.
   - Check identity, version, schema or metric before continuing.
5. Run verify.py and store the PASS output in evidence/verification.txt.
   - Save the named artefact under `lab-02-versioned-data-compute-and-environments/evidence/`.
   - Check identity, version, schema or metric before continuing.

## Verify

```bash
cd labs/lab-02-versioned-data-compute-and-environments
python3 solution/verify.py
```

Acceptance: The verifier finds a data version, pinned dependency versions and a justified compute choice.

## Troubleshooting

- 401/403: confirm identity and RBAC; do not hard-code secrets.
- 404: confirm workspace, asset name and version.
- Schema error: validate YAML against the current SDK v2 schema.
- Quota/SKU error: choose the trainer-approved CPU SKU or region.

## Cleanup

Stop compute and delete test endpoints. Ask before deleting shared resources.