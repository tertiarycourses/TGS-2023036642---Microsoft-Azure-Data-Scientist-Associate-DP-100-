# Lab 10 - DP-100 Capstone and Course Review

## Objectives

- Design an end-to-end Azure ML solution.
- Map tasks to Azure ML assets and services.
- Include language model optimization options.
- Create a cleanup and study plan.

## Scenario

You must recommend a production-ready Azure ML solution for customer churn prediction and a support knowledge assistant.

## Steps

### 1. Build a Solution Map

| Requirement | Azure Capability |
| --- | --- |
| Experiment workspace | Azure Machine Learning workspace |
| Reusable data | Data assets and datastores |
| Interactive exploration | Compute instance and notebooks |
| Scalable training | Compute cluster and jobs |
| Experiment tracking | MLflow |
| Repeatable workflow | Azure ML pipeline |
| Real-time predictions | Online endpoint |
| Monthly scoring | Batch endpoint |
| Knowledge assistant | Azure AI Foundry, prompt flow, RAG |

### 2. Draw the Architecture

Include:

```text
Data sources
Data assets
Compute
Training jobs
MLflow tracking
Model registry
Online endpoint
Batch endpoint
Monitoring
Prompt flow or RAG path
```

### 3. Add Responsible AI and Governance

Document:

- Data privacy.
- Bias and fairness.
- Human review.
- Model monitoring.
- Access control.
- Cost controls.
- Cleanup ownership.

### 4. Review Skills Areas

Rate confidence:

| Skill Area | Confidence 1-5 | Study Action |
| --- | --- | --- |
| Design and prepare ML solution |  |  |
| Explore data and run experiments |  |  |
| Train and deploy models |  |  |
| Optimize language models |  |  |

### 5. Clean Up Resources

If you created resources:

```bash
az group delete --name rg-dp100-lab --yes --no-wait
```

Confirm with your instructor before deleting shared resources.

### 6. Create a 7-Day Review Plan

1. Day 1: Workspace, data assets, compute, environments.
2. Day 2: AutoML and notebooks.
3. Day 3: MLflow, jobs, and tuning.
4. Day 4: Pipelines and components.
5. Day 5: Model registration and deployment.
6. Day 6: Prompt engineering, prompt flow, RAG, fine-tuning.
7. Day 7: Capstone review and mistakes log.

## Validation

You should have a solution map, architecture diagram, governance checklist, confidence matrix, and cleanup plan.

## Checkpoint Questions

1. Which Azure ML asset is most important for repeatability?
2. When would you use batch deployment?
3. What does MLflow track?
4. What is the difference between RAG and fine-tuning?

## Course Focus

The course goal is practical Azure ML solution design: prepare resources, run experiments, automate training, deploy responsibly, and understand language-model optimization patterns.
