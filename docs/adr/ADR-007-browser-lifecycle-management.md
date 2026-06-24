
## ADR-007

En `docs/adr/ADR-007-browser-lifecycle-management.md`, copia:

```md
# ADR-007: Browser Lifecycle Management

## Status

Accepted

## Context

The framework needs a clear strategy for managing the Playwright lifecycle.

The framework must decide:

- Who starts Playwright
- Who launches browsers
- Who creates browser contexts
- Who creates pages
- Who closes resources
- Who manages traces, videos, and screenshots

If lifecycle logic is scattered across tests, fixtures, pages, or components, the framework becomes difficult to maintain.

## Decision

Use:

- Sync Playwright API
- Static BrowserFactory
- BrowserManager instance per fixture
- BrowserContext returned by BrowserManager
- Page created from the context

## Lifecycle Flow

```text
Fixture
  ↓
BrowserManager
  ↓
BrowserFactory
  ↓
Playwright