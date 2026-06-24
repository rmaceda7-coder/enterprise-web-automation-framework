# ADR-005: Configuration Domain Modeling

## Status

Accepted

## Context

A flat settings model can become difficult to maintain as the framework grows.

Example of a flat model:

```python
settings.browser
settings.headless
settings.timeout
settings.video_on_failure
settings.locale
```

This approach mixes unrelated concerns and becomes harder to scale.

## Decision

We will model configuration by domains.

```text
Settings
│
├── BrowserSettings
├── ExecutionSettings
├── ArtifactSettings
└── LocalizationSettings
```

## Domains

### BrowserSettings

Responsible for browser-related execution settings.

```text
type
headless
slow_mo
viewport_width
viewport_height
```

### ExecutionSettings

Responsible for execution environment and timing.

```text
environment
base_url
timeout
```

### ArtifactSettings

Responsible for evidence generation.

```text
screenshot_on_failure
video_on_failure
trace_on_failure
```

### LocalizationSettings

Responsible for locale configuration.

```text
locale
```

## Expected Usage

```python
settings.browser.type
settings.browser.headless
settings.execution.base_url
settings.execution.timeout
settings.artifacts.video_on_failure
settings.localization.locale
```

## Consequences

### Positive

* Cleaner configuration access
* Better separation of responsibilities
* Easier future extension
* More readable framework code

### Trade-offs

* More classes
* Slightly higher initial complexity

## Final Decision

Use domain-based configuration models instead of a flat settings class.
