# Learner Guide - Microsoft Azure Data Scientist Associate (DP-100)

## Course Information

| Item | Details |
| --- | --- |
| Course Code | TGS-2023036642 |
| Course Title | Microsoft Azure Data Scientist Associate (DP-100) |
| Registration | https://www.tertiarycourses.com.sg/wsq-microsoft-azure-data-scientist-associate-dp-100.html |
| Microsoft Study Guide | https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-100 |

## Certification Status Note

The Microsoft Learn study guide currently states that Exam DP-100 was retired on June 1, 2026. These labs are therefore written as Azure data science courseware based on the published DP-100 skills outline and Azure Machine Learning practices, rather than as a guarantee of availability for a current exam appointment.

## Course Goal

This course helps learners design and implement data science and machine learning solutions on Azure. Learners will practice preparing Azure Machine Learning workspaces, managing data and compute, running experiments, tracking models with MLflow, implementing jobs and pipelines, deploying models, and understanding language-model optimization patterns such as prompt engineering, RAG, and fine-tuning.

## Prerequisites

- Python fundamentals.
- Basic machine learning concepts.
- Basic Azure navigation skills.
- Familiarity with notebooks is helpful.
- Access to Microsoft Learn, Azure Machine Learning studio, or an instructor-provided Azure subscription.

## Learning Outcomes

By the end of the course, learners should be able to:

- Design a machine learning solution on Azure.
- Create and manage Azure Machine Learning workspace resources.
- Create and manage data assets, datastores, compute, and environments.
- Use automated ML for tabular, vision, and NLP exploration.
- Use notebooks for data wrangling and custom model training.
- Track experiments and model training with MLflow.
- Plan hyperparameter tuning jobs.
- Run training scripts as Azure ML jobs.
- Build pipeline components and schedule pipeline runs.
- Register, deploy, test, and monitor online and batch model deployments.
- Explain prompt engineering, prompt flow, RAG, vector search, and fine-tuning concepts.

## Recommended Course Flow

### Day 1 - Workspace, Data, Compute, and AutoML

1. Course briefing and DP-100 study guide overview.
2. Lab 01: Azure ML Workspace, Resources, Governance.
3. Lab 02: Data Assets, Datastores, Compute, Environments.
4. Lab 03: Automated ML, Model Evaluation, Responsible AI.
5. Review: designing and preparing ML solutions.

### Day 2 - Experiments, Jobs, Pipelines, and Deployment

1. Lab 04: Notebooks, Data Wrangling, MLflow Experiments.
2. Lab 05: Hyperparameter Tuning and Training Jobs.
3. Lab 06: Azure ML Pipelines, Components, Scheduling.
4. Lab 07: Model Registration, Online and Batch Deployment.
5. Review: production ML lifecycle.

### Day 3 - Language Models and Capstone

1. Lab 08: Language Models, Prompt Engineering, Prompt Flow.
2. Lab 09: RAG, Vector Search, Fine-Tuning Concepts.
3. Lab 10: DP-100 Capstone and Course Review.
4. Final cleanup and personal study plan.

## Lab Environment Setup

### Step 1 - Confirm Azure Access

1. Open https://portal.azure.com/.
2. Sign in with an instructor-provided account or personal Azure account.
3. Confirm access to a subscription and resource group.
4. Set a budget alert if using a personal subscription.

### Step 2 - Create a Resource Group

```bash
az group create --name rg-dp100-lab --location southeastasia
```

### Step 3 - Open Azure Machine Learning Studio

1. Go to https://ml.azure.com/.
2. Select the correct directory and subscription.
3. Create or open a workspace.
4. Record workspace name, region, storage account, key vault, and application insights resource.

### Step 4 - Create a Notes File

Create:

```text
dp100-lab-notes.md
```

Record:

```text
Subscription:
Resource group:
Workspace:
Compute:
Dataset:
Model:
Endpoint:
Key learning points:
```

## Cost and Safety Guidelines

- Use small datasets.
- Stop or delete compute instances when not in use.
- Scale compute clusters to zero where possible.
- Delete online endpoints after testing.
- Avoid GPU compute unless explicitly required.
- Do not upload real confidential or personal data.
- Do not store secrets in notebooks or code.

## Lab Completion Standard

For each lab, learners should complete:

1. Scenario interpretation.
2. Guided implementation or design activity.
3. Validation checks.
4. Responsible AI or governance note.
5. Cleanup review.
6. One course takeaway.

## Final Review Checklist

Before completing the course, confirm that you can:

- Explain Azure ML workspace assets and compute choices.
- Explain data assets, datastores, environments, and registries.
- Compare AutoML, notebook training, script jobs, and pipeline training.
- Track experiments using MLflow concepts.
- Design a hyperparameter tuning strategy.
- Register and deploy models to online and batch endpoints.
- Explain prompt engineering, prompt flow, RAG, vector stores, Azure AI Search, and fine-tuning concepts.
- Explain responsible AI and monitoring requirements for production ML.
