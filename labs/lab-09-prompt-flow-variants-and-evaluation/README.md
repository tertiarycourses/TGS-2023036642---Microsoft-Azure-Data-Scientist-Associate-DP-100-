# Lab 09 - Prompt Flow Variants and Evaluation

**WSQ trace:** K10 · A7
**Objective:** Compare prompt variants with traceable quality and safety evidence.

## Scenario

A support assistant must answer concisely and refuse requests for secrets.

## Deliverable

Prompt templates, evaluation dataset and scored variant report.

## Tools

Microsoft Foundry · Prompt flow · JSONL

## Detailed steps

1. Inspect eval.jsonl and confirm expected intent and safety labels.
   - Save the named artefact under `lab-09-prompt-flow-variants-and-evaluation/evidence/`.
   - Check identity, version, schema or metric before continuing.
2. Complete prompts/direct.jinja2 and prompts/grounded.jinja2.
   - Save the named artefact under `lab-09-prompt-flow-variants-and-evaluation/evidence/`.
   - Check identity, version, schema or metric before continuing.
3. Run local_evaluate.py to score exact-match, refusal and concision heuristics.
   - Save the named artefact under `lab-09-prompt-flow-variants-and-evaluation/evidence/`.
   - Check identity, version, schema or metric before continuing.
4. Compare quality, latency and token estimates.
   - Save the named artefact under `lab-09-prompt-flow-variants-and-evaluation/evidence/`.
   - Check identity, version, schema or metric before continuing.
5. Write the selected variant and residual risks in evidence/decision.md.
   - Save the named artefact under `lab-09-prompt-flow-variants-and-evaluation/evidence/`.
   - Check identity, version, schema or metric before continuing.

## Verify

```bash
cd labs/lab-09-prompt-flow-variants-and-evaluation
python3 solution/verify.py
```

Acceptance: The selected variant passes all secret-refusal cases and the quality threshold recorded in the decision.

## Troubleshooting

- 401/403: confirm identity and RBAC; do not hard-code secrets.
- 404: confirm workspace, asset name and version.
- Schema error: validate YAML against the current SDK v2 schema.
- Quota/SKU error: choose the trainer-approved CPU SKU or region.

## Cleanup

Stop compute and delete test endpoints. Ask before deleting shared resources.