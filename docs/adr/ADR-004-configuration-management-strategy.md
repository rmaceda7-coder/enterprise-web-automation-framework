# ADR-004: Configuration Management Strategy

## Status

Accepted

## Context

The framework needs a centralized and scalable configuration strategy.

Configuration values should control execution behavior without requiring code changes.

Examples:

* Browser type
* Headless mode
* Base URL
* Timeout
* Slow motion
* Screenshots
* Videos
* Traces
* Locale
* Viewport size

## Decision

We will use:

* `.env` file at the project root
* `pydantic-settings`
* Strongly typed settings
* A single shared `settings` instance

The `.env` file will contain flat environment variables, while the framework will expose grouped configuration domains through Python models.

## Configuration Flow

```text
.env
  ↓
EnvironmentVariables
  ↓
Settings
  ↓
Framework
```

## Initial Variables

```text
ENV
BROWSER
HEADLESS
BASE_URL
TIMEOUT
SLOW_MO
SCREENSHOT_ON_FAILURE
VIDEO_ON_FAILURE
TRACE_ON_FAILURE
LOCALE
VIEWPORT_WIDTH
VIEWPORT_HEIGHT
```

## Rules

Only `core/config/settings.py` is allowed to read environment variables.

The rest of the framework must consume configuration through:

```python
settings.browser.type
settings.execution.base_url
settings.artifacts.trace_on_failure
settings.localization.locale
```

Direct usage of `os.getenv()` outside the configuration layer is not allowed.

## Consequences

### Positive

* Centralized configuration
* Strong typing
* Easier CI/CD integration
* Better maintainability
* Safer execution behavior

### Trade-offs

* Slightly more initial code
* Requires understanding of Pydantic Settings

## Final Decision

Use `.env` plus `pydantic-settings` as the framework configuration strategy.
