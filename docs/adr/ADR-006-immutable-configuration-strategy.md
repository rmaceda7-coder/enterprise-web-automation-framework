# ADR-006: Immutable Configuration Strategy

## Status

Accepted

## Context

Framework configuration should be predictable and safe during execution.

Mutable settings can introduce hidden side effects.

Example of what we want to prevent:

```python
settings.browser.headless = True
settings.execution.timeout = 1000
```

This can cause unpredictable behavior, especially during parallel execution.

## Decision

All framework settings will be immutable.

The configuration will be loaded once and exposed through a single shared instance:

```python
settings = Settings.load()
```

After loading, configuration values cannot be modified.

## Validation

Attempting to modify a setting should raise an error.

Example:

```python
settings.browser.headless = True
```

Expected result:

```text
Instance is frozen
```

## Benefits

* More predictable execution
* Safer parallelism
* Easier debugging
* No runtime configuration mutation
* Production-ready behavior

## Consequences

### Positive

* Prevents accidental changes
* Encourages configuration-driven execution
* Improves framework reliability

### Trade-offs

* Configuration changes require `.env`, CLI, or CI variable updates
* Runtime mutation is intentionally not supported

## Final Decision

Framework settings must be immutable.
