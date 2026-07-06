# Lab 06 - Azure ML Pipelines, Components, Scheduling

## Objectives

- Explain Azure ML pipeline components.
- Design a multi-step training pipeline.
- Pass data between pipeline steps.
- Monitor and troubleshoot pipeline runs.
- Plan scheduling.

## Scenario

The team wants to automate data preparation, training, evaluation, and registration instead of running notebooks manually.

## Steps

### 1. Draw a Pipeline

Create a flow:

```text
Prepare data
Train model
Evaluate model
Register model
Optional deploy approval
```

### 2. Define Components

For each component, record:

```text
Name
Inputs
Outputs
Code file
Environment
Command
Compute
```

### 3. Plan Data Passing

Document how prepared data output from one step becomes training input for the next step.

### 4. Schedule a Pipeline

Write:

```text
Trigger:
Frequency:
Input dataset:
Owner:
Failure notification:
Retry rule:
```

### 5. Monitor and Troubleshoot

For pipeline runs, review:

- Run graph.
- Step status.
- Logs.
- Input and output artifacts.
- Failed component error messages.

## Validation

You should have a pipeline diagram, component definitions, data passing plan, schedule plan, and monitoring checklist.

## Cleanup

Delete training-only scheduled runs or disable schedules if instructed.

## Checkpoint Questions

1. Why use pipelines instead of notebooks?
2. What is a component?
3. How do pipeline steps share data?
4. What should be monitored in a failed pipeline run?

## Course Focus

Pipelines turn experiments into repeatable production-oriented workflows.
