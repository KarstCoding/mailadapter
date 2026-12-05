# ADR-0001: Explicit Synchronous and Asynchronous Client Interfaces

| Metadata | Value               |
|----------|---------------------|
| Status   | Accepted            |
| Date     | 2026-12-04          |
| Scope    | Client architecture |

## Context

The library provides synchronous and asynchronous interfaces for email operations through IMAP and, subsequently, SMTP.

Both interfaces expose largely identical functionality and share the same underlying protocol implementation. Maintaining separate public interfaces introduces a degree of duplication, particularly in method declarations, type annotations and convenience methods.

Several approaches were considered to eliminate this duplication, including generic base classes, metaclasses, dynamic method transformation and automated code generation.

As an open-source library, the project prioritizes readability, maintainability, static type safety and accessibility to external contributors.

## Decision

Synchronous and asynchronous clients shall expose explicitly defined public methods.

Shared protocol logic shall be implemented in private base classes or dedicated internal components. Public client implementations shall delegate to these components without duplicating protocol-specific logic.

Asynchronous clients shall initially execute blocking protocol operations through `asyncio.to_thread()`.

The following principles apply:

- Public methods shall have explicit signatures and return type annotations.
- Asynchronous public methods shall be declared using `async def`.
- Connection management, protocol execution, search construction and input normalization shall remain centralized.
- Dynamic method generation shall not be used solely to eliminate public interface duplication.
- Automated tests shall verify API parity between synchronous and asynchronous clients.

## Alternatives Considered

### Metaclass-based method generation

Dynamically generate asynchronous methods from synchronous client implementations.

**Advantages:**

- Single authoritative interface definition.
- Reduced method declaration duplication.
- Automatic propagation of new methods.

**Disadvantages:**

- Reduced static type-checking reliability.
- Increased implementation and debugging complexity.
- Potential inconsistencies in nested method execution.
- Higher cognitive overhead for contributors.

**Rejected:** The complexity introduced is disproportionate to the duplication eliminated.

### Generic base classes with polymorphic return types

Define shared convenience methods in a generic base class, parameterized by synchronous results or asynchronous awaitables.

**Advantages:**

- Single definition of convenience methods.
- Native generic type-checking support.
- No dynamic method generation.

**Disadvantages:**

- Inherited asynchronous convenience methods are not coroutine functions themselves.
- Less intuitive execution semantics.
- Potential incompatibility with coroutine introspection.

**Rejected:** Explicit coroutine methods provide clearer and more predictable public interfaces.

### Automated code generation

Generate asynchronous client implementations from synchronous source code during development.

**Advantages:**

- Single authoritative implementation.
- Explicit generated methods.
- Static type-checking compatibility.

**Disadvantages:**

- Additional development tooling.
- Generated source code requires synchronization and validation.
- Increased complexity within the contribution workflow.

**Rejected:** The current API surface does not justify dedicated code-generation infrastructure.

## Consequences

### Positive

- Public interfaces remain explicit and discoverable.
- Static analysis and IDE autocompletion are supported naturally.
- Debugging does not require understanding dynamic method transformations.
- Contributors can modify client implementations using conventional Python patterns.
- Shared protocol behavior remains centralized.
- Architectural complexity remains proportionate to functional requirements.

### Negative

- Public method declarations are intentionally duplicated.
- Interface changes may require modifications to both client implementations.
- API parity must be maintained through automated testing.
- Thread-backed asynchronous operations cannot be forcibly terminated through coroutine cancellation alone.

## Verification

Continuous integration shall verify that corresponding synchronous and asynchronous clients expose equivalent public methods and compatible signatures.

Tests shall additionally verify that asynchronous public methods are coroutine functions and that both interfaces produce equivalent functional results.

## Reconsideration Criteria

This decision may be revisited if:

- The public API grows substantially.
- Interface duplication becomes a recurring source of maintenance defects.
- Native asynchronous protocol implementations become necessary.
- Automated generation offers a demonstrable maintenance benefit without compromising readability or type safety.

## Rationale

Avoiding duplication is an important engineering principle, but it does not take precedence over readability, correctness or maintainability.

The limited duplication of public method declarations is an intentional trade-off. It preserves explicit execution semantics and reduces the cognitive overhead associated with contributing to the library.

Abstractions and advanced language features should be introduced in response to concrete engineering requirements rather than for their own sake.