## ADDED Requirements

### Requirement: Containerized execution
The system MUST provide a Dockerfile that packages the command-line application using Python 3.12.

The containerized application MUST support file-based CSV input and output when host directories are mounted into the container.

The containerized application MUST support stdin/stdout execution.

The container image MUST NOT require installed third-party packages to be committed to the repository.

#### Scenario: Run with mounted CSV files
- **GIVEN** the Docker image has been built
- **AND** the input CSV exists under `data/input/`
- **WHEN** the user runs the container with the `data/` directory mounted
- **THEN** the application MUST read the input CSV
- **AND** write the generated standings CSV to `data/output/`

#### Scenario: Run with stdin/stdout
- **GIVEN** the Docker image has been built
- **WHEN** the user pipes CSV content into the container through stdin
- **THEN** the application MUST write the standings CSV to stdout
