# ADR-008: Explicit Fixture Strategy

## Status

Accepted

## Context

The framework needs a Pytest fixture strategy that supports browser isolation, scalability, and readable test design.

Using Playwright's default `page` fixture is simple, but it hides framework lifecycle decisions and exposes low-level automation details too early.

## Decision

The framework will expose an explicit `browser_context` fixture.

Tests and higher-level framework layers will receive a `BrowserContext`, not a raw Playwright `page`.

## Fixture Style

Preferred:

```python
def test_example(browser_context):
    page = browser_context.new_page()