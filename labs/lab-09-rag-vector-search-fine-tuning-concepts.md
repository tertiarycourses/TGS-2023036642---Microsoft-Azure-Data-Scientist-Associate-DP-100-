# Lab 09 - RAG, Vector Search, Fine-Tuning Concepts

## Objectives

- Explain retrieval augmented generation.
- Prepare data for RAG conceptually.
- Explain chunking, embeddings, and vector stores.
- Describe Azure AI Search as an index store.
- Compare RAG and fine-tuning.

## Scenario

The AI assistant must answer questions from internal policy documents. The team is deciding between RAG and fine-tuning.

## Steps

### 1. Explain RAG

Write:

```text
User question
Retrieve relevant documents
Add retrieved context to prompt
Generate grounded answer
Return response with source references
```

### 2. Prepare Data for RAG

Document:

- Clean documents.
- Remove duplicates.
- Split into chunks.
- Create embeddings.
- Store vectors.
- Index metadata.

### 3. Design a Vector Store

Record:

```text
Document ID
Chunk text
Embedding vector
Source URL
Updated date
Security label
```

### 4. Review Azure AI Search

Explain how Azure AI Search can support keyword search, vector search, hybrid retrieval, and filtering.

### 5. Compare RAG and Fine-Tuning

| Approach | Use When |
| --- | --- |
| RAG | Need answers grounded in changing enterprise documents |
| Fine-tuning | Need model behavior, style, or task performance adapted using training examples |

### 6. Fine-Tuning Plan

Document:

```text
Training examples
Base model
Validation data
Evaluation metric
Safety review
Cost review
```

## Validation

You should have RAG flow, data prep checklist, vector store design, Azure AI Search notes, and RAG/fine-tuning comparison.

## Cleanup

Delete indexes or deployments created only for training if instructed.

## Checkpoint Questions

1. What is RAG?
2. What is an embedding?
3. Why is chunking important?
4. When is fine-tuning more appropriate than RAG?

## Course Focus

RAG grounds language model outputs in enterprise data, while fine-tuning changes model behavior using examples.
