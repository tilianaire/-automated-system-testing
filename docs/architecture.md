
# System Architecture

## 1. Overview

The Automated System Testing Framework uses a modular,
client-server architecture to simulate system operating
conditions and automatically verify operational requirements.

The framework separates system simulation, verification logic,
test execution, and reporting into distinct components.

## 2. System Components

### simulator.py

Acts as the simulated system under test (SUT).

Responsibilities:
- Host a local HTTP server.
- Expose system information through API endpoints.
- Simulate healthy, degraded, and outage conditions.
- Generate simulated resource utilization values.
- Return system information in JSON format.

### checks.py

Acts as the verification engine and HTTP client.

Responsibilities:
- Send HTTP GET requests to the simulator.
- Deserialize JSON responses.
- Evaluate system health and database connectivity.
- Compare resource utilization against defined thresholds.
- Handle communication failures.
- Return test results and resource measurements.

### main.py

Acts as the test orchestrator.

Responsibilities:
- Execute individual system checks.
- Collect and summarize test results.
- Calculate passed and failed test counts.
- Record testing timestamps.
- Generate and store test reports.

## 3. Communication Interface

The framework communicates with the simulated system using
HTTP requests over the local loopback interface.

Server address: 127.0.0.1
Server port: 8080
Request method: GET
Response format: JSON

| Endpoint | Purpose | Returned Data |
|---|---|---|
| /health | Operational health | System status |
| /database | Database connectivity | Connection status |
| /metrics | Resource utilization | CPU, memory, and disk percentages |

## 4. Architecture Diagram

```mermaid
flowchart TD
    A[User] --> B[main.py]
    B -->|Execute checks| C[checks.py]
    C -->|HTTP GET requests| D[simulator.py]
    D -->|JSON responses| C
    C -->|Test results and measurements| B
    B -->|Generate report| E[reports/]
```

## 5. System Data Flow

1. The operator starts the simulator and selects a scenario.
2. The simulator initializes the corresponding system state.
3. The operator executes main.py.
4. main.py calls the verification functions in checks.py.
5. checks.py sends HTTP requests to the simulator.
6. The simulator returns system information as JSON.
7. checks.py evaluates the returned information against
   defined acceptance criteria.
8. Verification results are returned to main.py.
9. main.py calculates the test summary.
10. A timestamped test report is saved.

## 6. Design Decisions

- Modular architecture separates responsibilities.
- HTTP provides a standardized communication interface.
- JSON provides structured system information.
- Boolean values represent individual verification outcomes.
- Randomized resource values provide variation between
  simulator sessions.
- Timestamped reports support historical test analysis.
- Python standard libraries eliminate external dependencies.

## 7. Architecture Limitations

- The simulator represents a system rather than monitoring
  actual infrastructure.
- Communication is restricted to the local machine.
- Resource values remain constant during each simulator session.
- Test execution is sequential.
- Reports are stored locally.
- Authentication and encryption are not implemented.
