# Lab 10 - RAG Architecture and Capstone Recommendation

**WSQ trace:** K9-K10 · A8
**Objective:** Design and evaluate a governed RAG solution and final recommendation.

## Scenario

An internal policy assistant must return grounded answers with source evidence.

## Deliverable

Chunk/index schema, local retrieval demo, evaluation report and architecture recommendation.

## Tools

Azure AI Search · Microsoft Foundry · Python

## Detailed steps

1. Review policies/ and run chunk_documents.py to create versioned chunks.
   - Save the named artefact under `lab-10-rag-architecture-and-capstone-recommendation/evidence/`.
   - Check identity, version, schema or metric before continuing.
2. Validate index_schema.json fields, vector dimensions and security filters.
   - Save the named artefact under `lab-10-rag-architecture-and-capstone-recommendation/evidence/`.
   - Check identity, version, schema or metric before continuing.
3. Run retrieve_local.py for the supplied evaluation questions.
   - Save the named artefact under `lab-10-rag-architecture-and-capstone-recommendation/evidence/`.
   - Check identity, version, schema or metric before continuing.
4. Calculate recall@k and citation coverage from evaluation.jsonl.
   - Save the named artefact under `lab-10-rag-architecture-and-capstone-recommendation/evidence/`.
   - Check identity, version, schema or metric before continuing.
5. Complete recommendation.md with RAG versus fine-tuning rationale, controls, cost and owner.
   - Save the named artefact under `lab-10-rag-architecture-and-capstone-recommendation/evidence/`.
   - Check identity, version, schema or metric before continuing.

## Verify

```bash
cd labs/lab-10-rag-architecture-and-capstone-recommendation
python3 solution/verify.py
```

Acceptance: The report includes retrieval recall, citation coverage, prompt-injection controls and an evidence-backed deployment recommendation.

## Troubleshooting

- 401/403: confirm identity and RBAC; do not hard-code secrets.
- 404: confirm workspace, asset name and version.
- Schema error: validate YAML against the current SDK v2 schema.
- Quota/SKU error: choose the trainer-approved CPU SKU or region.

## Cleanup

Stop compute and delete test endpoints. Ask before deleting shared resources.