# ADR-0002: Exception-Based Error Handling

> **Scope**: Document decision clusters, not individual technology choices. Group related decisions that work together (e.g., "Frontend Stack" not separate ADRs for framework, styling, deployment).

- **Status:** Accepted
- **Date:** 2025-11-15
- **Feature:** 001-calculator-operations
- **Context:** The calculator library needs a clear and consistent way to report errors, such as non-numeric input or division by zero.

## Decision

Standard Python exceptions will be used for error handling. A `TypeError` will be raised for non-numeric inputs, and a `ValueError` will be raised for division by zero.

## Consequences

### Positive

- Follows standard Python conventions.
- Simple to implement and understand.
- Allows the calling code to handle errors using standard `try...except` blocks.

### Negative

- May not be suitable for more complex applications where a more structured error reporting mechanism is needed.

## Alternatives Considered

- **Return a custom error object**: This would involve defining a custom `Error` class and returning an instance of it when an error occurs. This was rejected as it adds unnecessary complexity for a simple library.

## References

- Feature Spec: `../../specs/001-calculator-operations/spec.md`
- Implementation Plan: `../../specs/001-calculator-operations/plan.md`
- Related ADRs: None
- Evaluator Evidence: None