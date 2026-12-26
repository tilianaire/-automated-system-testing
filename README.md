
# Automated System Testing Framework

A Python-based systems verification and testing framework
designed to simulate operational conditions, validate system
requirements, detect failures, and generate automated test reports.

## Project Overview

This project demonstrates fundamental systems engineering,
verification and validation (V&V), API testing, fault simulation,
and automated reporting concepts.

The framework evaluates a simulated system under normal and
abnormal operating conditions against predefined operational
requirements and resource utilization thresholds.

## Features

- Local HTTP server with JSON-based API endpoints
- Automated system health verification
- Database connectivity verification
- CPU, memory, and disk utilization monitoring
- Configurable operating scenarios
- Randomized resource utilization values
- Communication failure handling
- Automated pass/fail result calculation
- Timestamped test reports
- Requirements traceability
- Formal test case documentation

## Technologies

- Python 3
- HTTP
- JSON
- Git
- GitHub
- Markdown

The framework uses Python standard libraries and does not
require external dependencies.

## System Architecture

```mermaid
flowchart TD
    A[Operator] --> B[main.py]
    B -->|Execute checks| C[checks.py]
    C -->|HTTP GET| D[simulator.py]
    D -->|JSON response| C
    C -->|Verification results| B
    B -->|Generate report| E[reports/]
```

## Project Structure

```text
automated-system-testing/
├── docs/
│   ├── architecture.md
│   ├── requirements.md
│   └── test_cases.md
├── reports/
├── checks.py
├── main.py
├── simulator.py
├── .gitignore
└── README.md
```

## API Endpoints

| Endpoint | Description |
|---|---|
| /health | Returns operational health status |
| /database | Returns database connectivity status |
| /metrics | Returns CPU, memory, and disk utilization |

## System Requirements

| Requirement ID | Description | Acceptance Criteria |
|---|---|---|
| REQ-001 | System health | Healthy status |
| REQ-002 | Database connectivity | Connected |
| REQ-003 | CPU utilization | <= 85% |
| REQ-004 | Memory utilization | <= 85% |
| REQ-005 | Disk utilization | <= 90% |

## Operating Scenarios

| Scenario | Expected Passed Checks | Expected Failed Checks |
|---|---|---|
| Healthy system | 5 | 0 |
| Degraded system | 2 | 3 |
| System outage | 0 | 5 |
| Server unavailable | 0 | 5 |

## Getting Started

### Prerequisites

- Python 3
- Git (optional)

### Running the Simulator

Open a terminal in the project directory and execute:

```bash
python simulator.py
```

Select one of the available operating scenarios:

```text
1. Healthy system
2. Degraded system
3. System Outage
```

The simulator runs locally at:

```text
http://127.0.0.1:8080
```

### Running the Testing Framework

Open a second terminal in the project directory and execute:

```bash
python main.py
```

The framework will execute five system checks, display the
verification results, and generate a timestamped report in
the reports directory.

## Example Test Report

The following is an example report for a degraded system.

```text
Automated System Testing Report
Test Started: 2026-12-26 16:30:00 Local
----------------------------------
System health: FAIL
Database connectivity: PASS
CPU utilization: FAIL (94%), Maximum: 85%
Memory utilization: FAIL (89%), Maximum: 85%
Disk utilization: PASS (42%), Maximum: 90%
----------------------------------
Total tests: 5
Passed tests: 2
Failed tests: 3
```

## Verification and Validation

The framework verifies operational requirements through
automated API requests and threshold comparisons.

Formal test cases evaluate normal operating conditions,
degraded conditions, simulated outages, communication
failures, invalid input handling, and report generation.

A successful test scenario does not necessarily require
all system checks to pass. The framework must correctly
identify both acceptable and unacceptable system conditions.

## Technical Documentation

- [System Requirements](docs/requirements.md)
- [System Architecture](docs/architecture.md)
- [Test Cases and Validation](docs/test_cases.md)

## Current Limitations

- System conditions and resource values are simulated.
- Database connectivity is represented by a Boolean value.
- Communication is restricted to the local machine.
- Tests are executed sequentially.
- Resource thresholds are hardcoded.
- Successful API responses are assumed to have valid structures.
- Reports generated within the same second may overwrite each other.

## Future Improvements

- Configurable resource utilization thresholds
- Automated unit and integration testing
- Improved API response validation
- Structured logging
- Continuous integration using GitHub Actions
- Docker containerization

## Author

Tilian Vrazel
