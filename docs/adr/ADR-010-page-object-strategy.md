# ADR-010: Page Object Strategy

## Status

Accepted

## Context

The framework needs a clear strategy to model full web pages without exposing locators or Playwright implementation details to tests.

Direct Playwright usage inside tests would create tight coupling and reduce readability.

## Decision

The framework will use Page Objects for full-page abstractions.

Pages will know:

- Playwright `Page`
- Page-specific locators
- Components used by the page

Tests will not know:

- Playwright locators
- CSS selectors
- XPath selectors
- Low-level UI interaction details

## Dependency Direction

```text
Test
  ↓
Flow
  ↓
Page
  ↓
Component
  ↓
Playwright

Rules
Tests must not call page.locator(...).
Tests must not define selectors.
Pages are responsible for page structure.
Components are responsible for reusable UI behavior.
Flows are responsible for user journeys.
Pages should expose business-readable methods.
BasePage

BasePage will encapsulate common page behavior such as:

Opening a page
Reading the title
Waiting for load state
Consequences
Positive
More readable tests
Better locator encapsulation
Easier maintenance when UI changes
Clear ownership of page structure
Trade-offs
More classes
More upfront design
Final Decision

Use Page Objects with a BasePage abstraction and page-specific classes such as GoogleHomePage.