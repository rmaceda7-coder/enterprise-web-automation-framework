# ADR-002: Dependency Management Strategy

## Status

Accepted

## Context

The framework needs a dependency management strategy that is simple, reproducible, compatible with CI/CD, and professional enough for a production-style Python project.

We considered three options:

1. A single `requirements.txt`
2. Multiple requirement files
3. `pyproject.toml`

## Decision

We will use a hybrid approach:

* `pyproject.toml` as the main project configuration file.
* `requirements/base.txt` for runtime and framework dependencies.
* `requirements/dev.txt` for development dependencies.

## Rationale

A single `requirements.txt` is simple but limited.

A folder-based requirements strategy is compatible with CI/CD and Docker, but it does not provide full project metadata or tool configuration.

`pyproject.toml` is the modern Python standard and allows us to configure:

* Project metadata
* Pytest
* Ruff
* Black
* MyPy
* Tooling rules

The hybrid strategy gives us modern Python project configuration while preserving simple installation commands.

## Installation Strategy

For local development:

```bash
pip install -r requirements/dev.txt
```

For minimal runtime execution:

```bash
pip install -r requirements/base.txt
```

## Decision Against Poetry

We will not use Poetry at this stage.

Reason:

* It adds another tool dependency.
* Recruiters or reviewers should be able to run the project with Python and pip only.
* The project should remain easy to execute in CI/CD and Docker.

## Consequences

### Positive

* Simple setup using pip.
* Modern configuration using `pyproject.toml`.
* Easy compatibility with GitHub Actions.
* Clear separation between base and development dependencies.

### Trade-offs

* Some dependency duplication may exist.
* Manual updates may be needed between `pyproject.toml` and requirement files.

## Final Decision

Use `pyproject.toml` for project and tool configuration, while keeping `requirements/base.txt` and `requirements/dev.txt` for practical installation workflows.
