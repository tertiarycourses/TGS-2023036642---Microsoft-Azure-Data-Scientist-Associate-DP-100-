<div align="center">

# Microsoft Azure Data Scientist Associate (DP-100)

[![Course](https://img.shields.io/badge/WSQ-TGS--2023036642-1f6feb)](https://www.tertiarycourses.com.sg/wsq-microsoft-azure-data-scientist-associate-dp-100.html)
![Release](https://img.shields.io/badge/courseware-v9.0-108a73)
![Trainer deck](https://img.shields.io/badge/slides-123-6d3fd2)
![Labs](https://img.shields.io/badge/labs-10-c77600)
![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)

**Mechanism-led Azure data-science courseware with editable visuals, reproducible labs and evidence-based assessment alignment.**

[Course page](https://www.tertiarycourses.com.sg/wsq-microsoft-azure-data-scientist-associate-dp-100.html) · [Learner Guide](LG-Microsoft%20Azure%20Data%20Scientist%20Associate%20%28DP-100%29.md) · [Lab index](labs/README.md)

</div>

| Course detail | Information |
|---|---|
| Course code | `TGS-2023036642` |
| Programme | SkillsFuture WSQ |
| Duration | 2 days · 16 hours |
| Registration | [View course details and register](https://www.tertiarycourses.com.sg/wsq-microsoft-azure-data-scientist-associate-dp-100.html) |
| Funding | Up to 70% WSQ course-fee funding for eligible learners and employers. Eligibility and terms apply; see the registration page. |
| Provider | Tertiary Infotech Academy Pte Ltd (UEN 201200696W) |

## Course preview

![Screenshot of the DP-100 course page](screenshot.png)

## About this release

This repository contains the public v9.0 courseware and ten connected hands-on labs for **TGS-2023036642**. It covers governed Azure Machine Learning workspaces, versioned data and environments, experiments, MLflow, jobs, pipelines, online and batch deployment, prompt flow, retrieval-augmented generation and production recommendations.

> Microsoft retired Exam DP-100 on 1 June 2026. This WSQ course remains an Azure data-science skills programme and uses the final published DP-100 outline as a technical coverage framework; it does not promise an available exam appointment.

Key package features:

- 123-slide editable trainer deck with five native PowerPoint charts and two custom technical illustrations.
- Detailed Learner Guide procedures; the slide deck intentionally avoids step-by-step click paths.
- Two-day Lesson Plan aligned to exact slide and lab ranges.
- Ten self-contained labs with starter assets, solutions, evidence folders and local verification scripts.
- WA-SAQ and Practical Performance candidate papers delivered through the course LMS; answer keys remain trainer-only and are not in this public repository.

## Learning architecture

```text
Governed workspace
       │
       ├── Versioned data, compute and environments
       │          │
       │          └── AutoML + MLflow + responsible evaluation
       │                         │
       └── Jobs + components + pipelines
                                  │
                                  ├── Online and batch deployment
                                  │
                                  └── Prompt flow + RAG + evaluation
                                                   │
                                                   └── Evidence-backed recommendation
```

## Courseware

| Artifact | Purpose |
|---|---|
| [Trainer deck (PPTX)](courseware/WSQ%20-%20Master%20Trainer%20Slides%20-%20Microsoft%20Azure%20Data%20Scientist%20Associate%20%28DP-100%29%20-%20v9.0.pptx) | Editable, highly visual trainer presentation |
| [Trainer/learner slide PDF](courseware/WSQ%20-%20Master%20Trainer%20Slides%20-%20Microsoft%20Azure%20Data%20Scientist%20Associate%20%28DP-100%29%20-%20v9.0.pdf) | Portable slide rendering |
| [Learner Guide (DOCX)](courseware/LG-Microsoft%20Azure%20Data%20Scientist%20Associate%20%28DP-100%29.docx) | Detailed procedures, troubleshooting and acceptance checks |
| [Learner Guide (PDF)](courseware/LG-Microsoft%20Azure%20Data%20Scientist%20Associate%20%28DP-100%29.pdf) | Portable learner reference |
| [Lesson Plan (DOCX)](courseware/LP-Microsoft%20Azure%20Data%20Scientist%20Associate%20%28DP-100%29.docx) | Editable two-day delivery plan |
| [Lesson Plan (PDF)](courseware/LP-Microsoft%20Azure%20Data%20Scientist%20Associate%20%28DP-100%29.pdf) | Portable trainer reference |

## Lab catalogue

| Lab | Evidence-producing task |
|---:|---|
| [01](labs/lab-01-workspace-architecture-and-governance/README.md) | Workspace architecture and governance |
| [02](labs/lab-02-versioned-data-compute-and-environments/README.md) | Versioned data, compute and environments |
| [03](labs/lab-03-automl-baseline-and-responsible-evaluation/README.md) | AutoML baseline and responsible evaluation |
| [04](labs/lab-04-notebook-experiment-tracking-with-mlflow/README.md) | Notebook experiment tracking with MLflow |
| [05](labs/lab-05-hyperparameter-sweep-and-failure-diagnosis/README.md) | Hyperparameter sweep and failure diagnosis |
| [06](labs/lab-06-command-job-and-reusable-component/README.md) | Command job and reusable component |
| [07](labs/lab-07-pipeline-orchestration-and-scheduling/README.md) | Pipeline orchestration and scheduling |
| [08](labs/lab-08-online-and-batch-deployment-decision/README.md) | Online and batch deployment decision |
| [09](labs/lab-09-prompt-flow-variants-and-evaluation/README.md) | Prompt flow variants and evaluation |
| [10](labs/lab-10-rag-architecture-and-capstone-recommendation/README.md) | RAG architecture and capstone recommendation |

## Repository structure

```text
.
├── courseware/        # PPTX, PDFs, Learner Guide and Lesson Plan
├── labs/              # ten self-contained lab folders
├── README.md
└── screenshot.png
```

Private assessment answer keys, reference materials, release evidence, environment files and build tooling are deliberately excluded from the public tree.

## Getting started

1. Clone the repository.
2. Open the Learner Guide and complete the labs in numerical order.
3. Use synthetic data and a training subscription only; never store credentials in source files or evidence.
4. Run each lab verifier from that lab directory:

```bash
cd labs/lab-01-workspace-architecture-and-governance
python3 solution/verify.py
```

5. Stop compute and remove test endpoints after the acceptance check.

## Courseware distribution

The verified release is published through the course Google Drive folder and linked from LMS-TMS. GitHub contains only the public courseware/lab tree; learner assessment papers are served by the LMS, while marking guides remain trainer-only.

## Contributing

Open an issue or discussion before proposing material changes. Contributions should preserve course-code identity, avoid real credentials and learner data, keep every lab self-contained, and include a passing local verifier.

## References

- [Microsoft DP-100 study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-100)
- [Azure Machine Learning documentation](https://learn.microsoft.com/en-us/azure/machine-learning/)
- [MLflow with Azure Machine Learning](https://learn.microsoft.com/en-us/azure/machine-learning/concept-mlflow)
- [Microsoft Foundry documentation](https://learn.microsoft.com/en-us/azure/ai-foundry/)

## Developed by

[Tertiary Infotech Academy Pte Ltd](https://www.tertiarycourses.com.sg/) · Singapore
