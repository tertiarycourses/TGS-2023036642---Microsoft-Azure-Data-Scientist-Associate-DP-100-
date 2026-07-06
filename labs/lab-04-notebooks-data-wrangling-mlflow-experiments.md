# Lab 04 - Notebooks, Data Wrangling, MLflow Experiments

## Objectives

- Use notebooks for exploration.
- Wrangle data interactively.
- Track experiments with MLflow concepts.
- Evaluate custom model training.

## Scenario

AutoML produced a baseline model, but the data science team wants a custom experiment in a notebook with tracked metrics.

## Steps

### 1. Open a Compute Instance

1. Open Azure ML studio.
2. Start or create a small compute instance.
3. Open a notebook.
4. Record the compute size and cost-control plan.

### 2. Load Data

In your notebook notes, document:

```text
Data source
Rows and columns
Target column
Missing values
Feature columns
Train/test split
```

### 3. Wrangle Data

Plan transformations:

- Drop duplicate rows.
- Handle missing values.
- Encode categorical values.
- Scale numeric values where appropriate.
- Split training and validation data.

### 4. Track with MLflow

Record the MLflow concepts:

```text
Experiment
Run
Parameter
Metric
Artifact
Model
```

### 5. Evaluate the Model

Capture:

- Training metric.
- Validation metric.
- Confusion matrix or error metric.
- Notes on overfitting.
- Responsible AI considerations.

## Validation

You should have notebook notes, transformation plan, MLflow concept map, and evaluation notes.

## Cleanup

Stop compute instances when finished.

## Checkpoint Questions

1. Why are notebooks useful for exploration?
2. What does MLflow track?
3. What is an artifact?
4. Why should experiments be reproducible?

## Course Focus

Notebook experiments should move toward repeatable tracked runs, not remain one-off manual work.
