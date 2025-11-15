<!--
Sync Impact Report:
- Version change: 1.0.0 → 1.1.0
- Modified principles: None
- Added sections: None
- Removed sections: None
- Templates requiring updates: None
- Follow-up TODOs: None
-->
# Calculator Project Constitution

## Core Principles

### I. Test-Driven Development
Write tests first (TDD approach). Tests must be written before the implementation, they must fail before implementation, and then the implementation should make them pass.

### II. Modern Python with Type Hints
Use Python 3.12+ with type hints everywhere. This ensures code is modern, readable, and less prone to runtime errors.

### III. Clean and Readable Code
Keep code clean and easy to read. Follow essential OOP principles: SOLID, DRY, KISS.

### IV. Architectural Decision Records
Document important decisions with ADRs. This provides a historical context for architectural choices.

### V. Version Control with Git
Keep all project files in git. All changes must be tracked.

## Technical Stack

- Python 3.12+ with UV package manager
- pytest for testing

## Quality Requirements

- All tests must pass before merging code.
- Achieve at least 80% code coverage.
- Use dataclasses for data structures to ensure immutability and clarity.
- All functions must include type hints on parameters and return types.
  - Example: `def add(a: float, b: float) -> float:`
- All functions must include docstrings explaining what they do.
  - Example: `"""Add two numbers and return the sum."""`
- Follow PEP 8 naming conventions (lowercase_with_underscores for functions).
- Lines must be under 100 characters.
- No magic numbers; use named constants.
  - Bad: `if x > 10:`
  - Good: `if x > MAX_POWER_EXPONENT:`

## Governance

This Constitution is the single source of truth for project standards. All development activities, code reviews, and architectural decisions must align with these principles. Amendments to this constitution require a pull request, discussion, and approval from the project maintainers.

**Version**: 1.1.0 | **Ratified**: 2025-11-15 | **Last Amended**: 2025-11-15