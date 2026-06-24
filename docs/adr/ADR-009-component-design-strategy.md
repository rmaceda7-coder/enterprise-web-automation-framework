# ADR-009: Component Design Strategy

## Status

Accepted

## Context

The framework needs reusable UI abstractions that can be shared across pages and applications.

High-traffic web applications such as Google, YouTube, GitHub, and Jenkins contain repeated UI patterns:

- Inputs
- Buttons
- Links
- Headers
- Menus
- Dialogs
- Cards
- Search bars

If every page interacts directly with Playwright locators, duplication and tight coupling will increase over time.

## Decision

Components will receive a Playwright `Locator`.

Pages are responsible for building locators.

Components are responsible for exposing reusable behavior.

## Design Rule

Preferred:

```python
InputComponent(page.locator("textarea[name='q']"))