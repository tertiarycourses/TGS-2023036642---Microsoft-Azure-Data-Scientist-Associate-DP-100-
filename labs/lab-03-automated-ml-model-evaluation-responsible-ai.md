# Lab 03 - Automated ML, Model Evaluation, Responsible AI

## Objectives

- Explain automated machine learning.
- Configure a small AutoML experiment conceptually.
- Review training options and metrics.
- Apply responsible AI evaluation.

## Scenario

The business wants a quick baseline churn model. You will use automated ML concepts to compare model candidates and evaluate tradeoffs.

## Steps

### 1. Choose the ML Task

Create a table:

| Scenario | AutoML Task |
| --- | --- |
| Predict churn yes/no | Classification |
| Predict monthly revenue | Regression |
| Forecast future demand | Forecasting |
| Classify images | Computer vision classification |
| Classify support text | NLP classification |

### 2. Configure AutoML Inputs

Document:

```text
Dataset
Target column
Primary metric
Training compute
Experiment name
Blocked algorithms if any
Validation strategy
```

### 3. Review Preprocessing and Algorithms

Explain why AutoML may handle:

- Missing values.
- Categorical encoding.
- Feature generation.
- Algorithm selection.
- Model ranking.

### 4. Evaluate Results

Record metrics such as:

```text
Accuracy
Precision
Recall
F1 score
ROC AUC
Mean absolute error
Root mean squared error
```

### 5. Responsible AI Review

Answer:

1. Could the dataset contain biased samples?
2. Which errors matter most?
3. Should the model be used without human review?
4. How will performance be monitored after deployment?

## Validation

You should have AutoML task mapping, configuration notes, metric notes, and responsible AI review.

## Cleanup

Delete any AutoML run outputs created only for training if instructed.

## Checkpoint Questions

1. What is automated machine learning?
2. Why does the primary metric matter?
3. Why should recall and precision both be considered?
4. How does responsible AI affect model evaluation?

## Course Focus

AutoML accelerates exploration, but data scientists still own task framing, metrics, validation, and responsible use.
