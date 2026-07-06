# Lab 01 - Azure ML Workspace, Resources, Governance

## Objectives

- Explain Azure Machine Learning workspace components.
- Create or inspect a workspace.
- Identify linked resources.
- Apply naming, tagging, and governance practices.

## Scenario

A data science team needs a controlled workspace for model experimentation and deployment. You must prepare the Azure Machine Learning environment.

## Steps

### 1. Open Azure Machine Learning Studio

1. Go to https://ml.azure.com/.
2. Sign in with your training account.
3. Select the correct subscription and directory.
4. Create or open a workspace.

### 2. Identify Linked Resources

Record:

```text
Workspace name
Resource group
Region
Storage account
Key vault
Application Insights
Container registry
```

### 3. Add Governance Notes

Document:

- Resource tags.
- Budget owner.
- Data owner.
- Allowed compute sizes.
- Who may create endpoints.
- Cleanup date.

### 4. Review Workspace Navigation

Find:

```text
Data
Jobs
Models
Endpoints
Compute
Environments
Registries
Notebooks
Automated ML
```

### 5. Create a Lab Resource Map

Draw:

```text
Resource group -> Azure ML workspace -> linked storage/key vault/app insights/container registry
```

## Validation

You should have workspace details, linked resource notes, governance notes, and a resource map.

## Cleanup

Keep the workspace for later labs.

## Checkpoint Questions

1. What is an Azure ML workspace?
2. Why does a workspace need linked storage?
3. Why is a key vault linked to the workspace?
4. Why should compute creation be governed?

## Course Focus

Data science work on Azure starts with workspace design, resource governance, and cost-aware compute choices.
