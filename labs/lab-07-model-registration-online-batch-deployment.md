# Lab 07 - Model Registration, Online and Batch Deployment

## Objectives

- Register an MLflow model.
- Explain model signatures.
- Compare online and batch deployments.
- Test deployed services.
- Plan monitoring and cleanup.

## Scenario

The team has a trained model. Business applications need real-time predictions, while analysts need monthly batch scoring.

## Steps

### 1. Register the Model

Document:

```text
Model name
Version
Training run
Input signature
Output signature
Metrics
Responsible AI notes
```

### 2. Compare Deployment Types

| Deployment | Best For |
| --- | --- |
| Online endpoint | Real-time request and response |
| Batch endpoint | Large offline scoring jobs |

### 3. Plan Online Deployment

Record:

```text
Endpoint name
Deployment name
Model version
Compute size
Instance count
Authentication
Traffic allocation
Test input
```

### 4. Plan Batch Deployment

Record:

```text
Batch input data
Output location
Compute target
Scoring script
Mini-batch size
Error threshold
```

### 5. Monitoring and Cleanup

Write how to monitor:

- Latency.
- Errors.
- Prediction volume.
- Data drift.
- Cost.

Delete endpoints when testing is complete.

## Validation

You should have model registration notes, deployment comparison, online plan, batch plan, and monitoring checklist.

## Cleanup

Delete test endpoints and deployments if created.

## Checkpoint Questions

1. What is a registered model?
2. When would you use an online endpoint?
3. When would you use a batch endpoint?
4. Why do endpoints cost money while running?

## Course Focus

Deployment decisions depend on latency, volume, cost, and operational monitoring.
