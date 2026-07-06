# Lab 05 - Hyperparameter Tuning and Training Jobs

## Objectives

- Define hyperparameter tuning.
- Select search spaces and sampling methods.
- Configure training jobs conceptually.
- Use logs to troubleshoot job failures.

## Scenario

The team has a working training script but wants to improve model performance by tuning hyperparameters and running jobs on managed compute.

## Steps

### 1. Identify Hyperparameters

Create examples:

| Model Type | Hyperparameters |
| --- | --- |
| Decision tree | max_depth, min_samples_split |
| Gradient boosting | learning_rate, n_estimators |
| Neural network | batch_size, learning_rate, epochs |

### 2. Define a Search Space

Document:

```text
learning_rate: 0.001 to 0.1
max_depth: 3 to 10
batch_size: 32, 64, 128
```

### 3. Select Sampling Method

Compare:

| Method | Use |
| --- | --- |
| Random sampling | Good general starting point |
| Grid sampling | Exhaustive small search spaces |
| Bayesian sampling | More efficient guided search |

### 4. Define Job Inputs

Record:

```text
Training script
Data input
Environment
Compute target
Parameters
Output path
Primary metric
Early termination policy
```

### 5. Troubleshoot Job Logs

List common failures:

- Missing package.
- Wrong data path.
- Insufficient compute quota.
- Script argument mismatch.
- Authentication or permission issue.

## Validation

You should have hyperparameter examples, search space, sampling method decision, job input plan, and troubleshooting notes.

## Cleanup

Cancel or delete failed runs if instructed. Scale compute clusters down when finished.

## Checkpoint Questions

1. What is a hyperparameter?
2. Why can tuning increase cost?
3. What is early termination?
4. Where would you look for job failure details?

## Course Focus

Managed training jobs need explicit data, compute, environment, parameters, metrics, and logging.
