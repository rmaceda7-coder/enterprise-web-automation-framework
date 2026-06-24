# ADR-003: Browser Management Strategy

## Status

Accepted

## Context

The framework needs a scalable strategy to manage browser automation.

Using Playwright directly inside tests would create tight coupling between tests and the automation engine.

Example to avoid:

```python
page.goto("https://www.google.com")
page.locator("input").fill("Playwright")

This approach makes tests harder to maintain and exposes low-level browser details.

Decision

The framework will avoid direct Playwright usage inside tests.

Browser interaction will be abstracted through framework layers:

tests
  ↓
flows
  ↓
services
  ↓
pages
  ↓
components
  ↓
fixtures
  ↓
BrowserManager
  ↓
BrowserFactory
  ↓
Playwright

Browser Support

The framework will support the following browsers from the beginning:

chromium
firefox
webkit
Design Rules
Tests must not call Playwright APIs directly.
Pages and components may interact with Playwright Page objects, but should expose business-readable methods.
Browser creation must be centralized.
Browser execution must be configuration-driven.
Consequences
Positive
Better test readability
Multi-browser support
Lower coupling
Easier future CI/CD integration
Better scalability
Trade-offs
More initial abstraction
More framework code before the first test
Final Decision

Use a centralized Browser Management Strategy based on BrowserManager and BrowserFactory.