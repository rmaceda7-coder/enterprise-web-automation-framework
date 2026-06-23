# ADR-001: Framework Architecture Strategy

## Status

Accepted

## Context

This project will implement an enterprise-level web automation framework using Python, Pytest, and Playwright.

The framework will validate high-traffic websites through UX-oriented and customer-focused test cases for:

* Google
* YouTube
* GitHub
* Jenkins

The objective is not only to automate tests, but to design a scalable, maintainable, production-ready framework suitable for a professional GitHub portfolio.

## Decision

We will use a layered architecture:

```text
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
core
  ↓
Playwright API
```

## Layer Responsibilities

### tests

Contain test cases and express what is being validated from the user's perspective.

Tests should be readable, concise, and focused on behavior.

### flows

Represent end-to-end user journeys.

Examples:

* Search flow
* Login flow
* Navigation flow
* Video playback flow

### services

Encapsulate reusable business or domain logic that may be shared across flows.

Examples:

* Authentication service
* Search service
* Navigation service

### pages

Represent full web pages and expose page-level behavior.

Examples:

* Google home page
* YouTube search results page
* GitHub repository page
* Jenkins dashboard page

### components

Represent reusable UI elements.

Examples:

* Header
* Search box
* Footer
* Login form
* Navigation menu

### core

Contain framework-level capabilities that should not depend on tests, pages, flows, or services.

Examples:

* Browser management
* Configuration management
* Logging
* Assertions
* Wait strategies
* Exceptions

## Dependency Rule

Dependencies must always point downward:

```text
tests → flows → services → pages → components → core
```

The following dependencies are forbidden:

```text
core → pages
core → flows
core → tests
components → tests
pages → tests
```

## Principles

The framework will follow:

* Clean Architecture
* Single Responsibility Principle
* DRY
* KISS
* YAGNI
* Configuration-driven execution
* Readable tests over low-level automation scripts

## Consequences

### Positive

* Tests will be easier to read.
* UI changes will have limited impact.
* Reusable components will reduce duplication.
* Business flows will be easier to maintain.
* Core framework behavior will be centralized.
* The project will scale better as the number of tests grows.

### Trade-offs

* Initial setup is more complex.
* More discipline is required when adding new files.
* The learning curve is higher than a simple tutorial framework.

## Final Decision

We accept the additional complexity because the purpose of this project is to build an enterprise-grade automation framework, not a simple Playwright demo.
