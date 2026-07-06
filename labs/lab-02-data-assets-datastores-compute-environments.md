# Lab 02 - Data Assets, Datastores, Compute, Environments

## Objectives

- Create or inspect data assets.
- Explain datastores.
- Configure compute concepts.
- Understand environments and registries.

## Scenario

The team needs repeatable access to training data and consistent compute environments for experiments and jobs.

## Steps

### 1. Review Datastores

In Azure ML studio, open `Data > Datastores` and record:

```text
Default datastore
Backing storage account
Authentication method
Container or file share
```

### 2. Create a Data Asset

1. Open `Data`.
2. Create a tabular or file data asset from a small sample dataset.
3. Add a clear name, version, and description.
4. Record the data asset path and version.

### 3. Review Compute Options

Create a table:

| Compute | Use |
| --- | --- |
| Compute instance | Interactive notebooks and development |
| Compute cluster | Scalable training jobs |
| Attached compute | External compute integration |
| Serverless compute | Managed compute for jobs where available |

### 4. Review Environments

Document:

```text
Curated environment
Custom environment
Conda dependencies
Docker image
Reusable runtime
```

### 5. Review Registries

Explain how registries help share models, components, and environments across workspaces.

## Validation

You should have datastore notes, a data asset record, compute comparison, environment notes, and registry explanation.

## Cleanup

Stop compute instances when finished. Do not delete shared datasets unless instructed.

## Checkpoint Questions

1. What is a data asset?
2. What is a datastore?
3. When would you use a compute cluster?
4. Why are environments reusable?

## Course Focus

Reusable assets and environments make experiments and training jobs more reliable.
