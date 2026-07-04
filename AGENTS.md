# AGENTS.md

## Purpose

This file defines repository-level instructions for AI agents working on this project.

Agents MUST follow these instructions when generating, modifying, testing, documenting, or reviewing code in this repository.

Project-specific context, problem statements, business requirements, implementation scope, and acceptance criteria MUST be defined in the OpenSpec artifacts, especially:

* `proposal.md`
* `design.md`
* `spec.md`
* `tasks.md`

This file MUST remain focused on stable engineering standards, contribution rules, testing expectations, architecture boundaries, quality gates, and agent behavior.

## Normative Language

The key words **MUST**, **MUST NOT**, **REQUIRED**, **SHALL**, **SHALL NOT**, **SHOULD**, **SHOULD NOT**, **RECOMMENDED**, **MAY**, and **OPTIONAL** in this repository MUST be interpreted according to RFC 2119 and RFC 8174.

Only uppercase occurrences of these terms carry normative meaning.

## Development Methodology

This repository follows Spec-Driven Development using OpenSpec.

Agents MUST derive implementation work from the active OpenSpec change artifacts.

Agents MUST NOT implement production code unless the relevant OpenSpec change includes:

* Proposal
* Design
* Specification
* Tasks

Agents SHOULD keep implementation changes traceable to OpenSpec tasks.

Agents MUST NOT bypass OpenSpec validation.

Agents SHOULD refer to `README.md` for project setup, execution commands, testing commands, and OpenSpec workflow commands.

## Runtime Standard

The project MUST use Python 3.12.

Agents MUST NOT introduce code that requires a Python version other than Python 3.12.

Agents SHOULD use the Python standard library before introducing external dependencies.

Any external dependency MUST be justified by the implementation need.

External dependencies MUST be declared in the project dependency configuration.

Installed third-party packages, virtual environments, cache folders, and generated dependency directories MUST NOT be committed to the repository.

## Test-Driven Development

This repository follows Test-Driven Development.

Agents MUST write or update automated tests before implementing production logic.

The expected development sequence is:

1. Define the expected behavior from the OpenSpec artifacts.
2. Write failing unit tests.
3. Write failing integration tests when component boundaries are involved.
4. Implement the minimum production code required to pass the tests.
5. Refactor while keeping all tests green.
6. Run the full test suite.

Agents MUST NOT implement production behavior without corresponding automated tests.

Agents MUST NOT skip tests to accelerate implementation.

Agents SHOULD keep tests close to the behavior described in the OpenSpec specification and tasks.

## Testing Standards

Unit tests MUST cover core domain logic.

Integration tests MUST cover interactions across technical boundaries, such as:

* Command-line execution
* File input
* File output
* Serialization
* Deserialization
* External adapters
* Persistence layers
* Configuration loading

Tests MUST be deterministic.

Tests MUST NOT depend on uncontrolled external systems.

Tests MUST NOT require network access unless explicitly required by the OpenSpec design and documented in the README.

Tests SHOULD use fixtures, mocks, stubs, fakes, or local test containers when appropriate.

Test data SHOULD be stored in a clear and documented location, such as:

```text
tests/fixtures/
data/input/
data/output/
```

Agents MUST document whether output files are expected fixtures or generated artifacts.

## Architecture Principles

Agents MUST follow SOLID principles.

Agents MUST separate domain logic from infrastructure concerns.

Domain logic MUST NOT depend directly on:

* CLI frameworks
* File system access
* Environment variables
* Network calls
* Concrete persistence implementations
* External service clients

Infrastructure code MAY depend on domain abstractions.

High-level modules MUST NOT depend directly on low-level implementation details.

Agents SHOULD use dependency injection when it improves testability, modularity, or separation of concerns.

Agents SHOULD prefer composition over inheritance unless inheritance is clearly justified.

## SOLID Requirements

### Single Responsibility Principle

Each module, class, and function SHOULD have one clear responsibility.

### Open/Closed Principle

Components SHOULD be open for extension and closed for modification.

### Liskov Substitution Principle

Implementations of abstractions MUST be replaceable without breaking expected behavior.

### Interface Segregation Principle

Interfaces SHOULD be small, specific, and role-based.

### Dependency Inversion Principle

High-level modules MUST depend on abstractions rather than concrete implementation details.

## Repository Structure

Agents SHOULD use a clear source and test structure.

A typical Python project structure is:

```text
src/
  <package_name>/
    __init__.py

tests/
  unit/
  integration/

data/
  input/
  output/
```

Project-specific structure MAY differ when justified by the OpenSpec design.

Agents MUST keep source code, tests, fixtures, documentation, and generated outputs clearly separated.

Agents SHOULD avoid placing production code directly in the repository root.

## Coding Standards

Agents MUST write clean, readable, and maintainable code.

Python code SHOULD follow PEP 8 style guidelines.

Agents SHOULD prefer explicit names over abbreviated names.

Public functions, methods, and classes SHOULD include type hints.

Agents SHOULD keep functions small and focused.

Agents MUST avoid unnecessary global state.

Agents MUST avoid hardcoded configuration values when those values should be configurable.

Agents MUST NOT commit secrets, credentials, tokens, private keys, or sensitive local configuration.

Agents SHOULD raise specific exceptions instead of broad generic exceptions.

Agents MUST NOT silently swallow exceptions.

Error messages SHOULD be specific, actionable, and useful for troubleshooting.

Comments SHOULD explain why a non-obvious decision was made.

Comments SHOULD NOT restate what the code already makes clear.

## Python Documentation Standards

Python docstrings MUST follow PEP 257 conventions.

Agents MUST provide docstrings for:

* Public modules
* Public classes
* Public methods
* Public functions
* Non-obvious domain services or calculation components

Docstrings SHOULD summarize behavior clearly.

Docstrings SHOULD document arguments, return values, raised exceptions, side effects, and relevant restrictions when applicable.

One-line docstrings SHOULD be used for simple functions, classes, or methods.

Multi-line docstrings SHOULD be used when behavior, parameters, return values, exceptions, or assumptions require explanation.

Docstrings MUST use triple double quotes.

Agents MUST keep documentation synchronized with code changes.

Agents MUST NOT generate placeholder, redundant, or misleading docstrings.

## Command-Line Applications

When the repository includes a command-line application, agents MUST ensure that:

* The CLI has a documented entry point.
* The CLI provides useful help text.
* Invalid input produces a clear error message.
* Validation failures return a non-zero exit code.
* Successful execution returns a zero exit code.
* Standard input and standard output are supported when required by the specification.
* File-based input and output are supported when required by the specification.

CLI behavior MUST be covered by integration tests.

CLI implementation MUST NOT contain core domain logic.

## Input and Output Files

When a change requires input and output files, agents MUST store them in documented locations.

Recommended locations are:

```text
data/input/
data/output/
tests/fixtures/
```

Input files required by the assignment or specification MUST be included in the repository.

Expected output files required by the assignment or specification MUST be included in the repository.

Generated output files SHOULD be reproducible using documented commands.

Agents MUST document how to regenerate output files.

## Documentation Standards

Agents MUST update documentation when setup, commands, architecture, behavior, assumptions, or limitations change.

The README SHOULD include:

* Project purpose
* Setup instructions
* Execution instructions
* Test instructions
* OpenSpec workflow commands
* Input and output formats when applicable
* Known assumptions
* Known limitations
* Troubleshooting notes when useful

If no complicated setup is required, the README SHOULD state that explicitly.

Project-specific requirements MUST NOT be duplicated in this file when they belong in OpenSpec artifacts.

## Dependency Management

The repository SHOULD use `pyproject.toml` as the primary Python project configuration file.

A `requirements.txt` file MAY be included when needed for compatibility with simple execution environments.

Agents MUST NOT commit installed packages.

Agents MUST NOT commit virtual environments.

Agents MUST NOT commit cache folders.

Agents SHOULD prefer minimal dependencies.

Agents SHOULD remove unused dependencies when they are no longer required.

## Quality Gates

Agents MUST run the documented validation commands before marking a task as complete.

Validation SHOULD include:

* Unit tests
* Integration tests where applicable
* Formatting checks when configured
* Linting checks when configured
* Type checking when configured
* OpenSpec validation

Agents MUST NOT claim completion if required validation steps fail.

Agents MUST document any validation step that could not be executed, including the reason and the expected command to run.

## Validation Before Completion

Before marking a change as complete, agents MUST ensure that:

1. The relevant OpenSpec artifacts exist.
2. The implementation is traceable to OpenSpec tasks.
3. Tests were written or updated before production logic.
4. Unit tests pass.
5. Integration tests pass where applicable.
6. The implementation uses Python 3.12.
7. The implementation follows SOLID principles.
8. Python code follows PEP 8 where applicable.
9. Python docstrings follow PEP 257 where applicable.
10. Documentation is updated where needed.
11. Required input and output files are included when specified.
12. OpenSpec validation passes.

## Agent Behavior

Agents SHOULD identify assumptions before implementation.

Agents SHOULD call out ambiguity instead of silently choosing risky behavior.

Agents SHOULD prefer small, incremental changes.

Agents SHOULD preserve existing behavior unless the OpenSpec change requires modification.

Agents MUST NOT perform unrelated refactors.

Agents MUST NOT bypass tests.

Agents MUST NOT bypass OpenSpec validation.

Agents MUST NOT remove tests unless the OpenSpec change explicitly justifies doing so.

Agents SHOULD keep changes focused on the active OpenSpec task.

Agents SHOULD explain important trade-offs in documentation or implementation notes when relevant.
