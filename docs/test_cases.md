
# System Test Cases

## 1. Purpose

This document defines the test cases used to verify the operational
requirements of the simulated system and evaluate the functionality
of the Automated System Testing Framework.

## 2. Test Environment

- Language: Python 3
- Server address: 127.0.0.1
- Server port: 8080
- Communication protocol: HTTP
- Response format: JSON
- Testing method: Automated API testing

## 3. Requirements Traceability

| Requirement ID | Test Description | Expected Result |
|---|---|---|
| REQ-001 | Verify system health | Status is healthy |
| REQ-002 | Verify database connectivity | Connected is true |
| REQ-003 | Verify CPU utilization | CPU <= 85% |
| REQ-004 | Verify memory utilization | Memory <= 85% |
| REQ-005 | Verify disk utilization | Disk <= 90% |

## 4. Test Scenarios

### TC-001: Healthy System

**Objective:** Verify that all system requirements are satisfied
under normal operating conditions.

**Procedure:**
1. Run simulator.py.
2. Select the healthy system scenario.
3. Run main.py in a separate terminal.
4. Review the terminal output and generated report.

**Expected Results:**
- System health: PASS
- Database connectivity: PASS
- CPU utilization: PASS
- Memory utilization: PASS
- Disk utilization: PASS
- Total passed: 5
- Total failed: 0

### TC-002: Degraded System

**Objective:** Verify that the framework detects degraded
operating conditions.

**Procedure:**
1. Run simulator.py.
2. Select the degraded system scenario.
3. Run main.py.
4. Review the terminal output and generated report.

**Expected Results:**
- System health: FAIL
- Database connectivity: PASS
- CPU utilization: FAIL
- Memory utilization: FAIL
- Disk utilization: PASS
- Total passed: 2
- Total failed: 3

### TC-003: System Outage

**Objective:** Verify that the framework detects a simulated
system-wide operational failure.

**Procedure:**
1. Run simulator.py.
2. Select the system outage scenario.
3. Run main.py.
4. Review the terminal output and generated report.

**Expected Results:**
- System health: FAIL
- Database connectivity: FAIL
- CPU utilization: FAIL
- Memory utilization: FAIL
- Disk utilization: FAIL
- Total passed: 0
- Total failed: 5

### TC-004: Server Unavailable

**Objective:** Verify that the framework handles an unavailable
server without crashing.

**Procedure:**
1. Ensure the simulator is not running.
2. Run main.py.
3. Review the terminal output and generated report.

**Expected Results:**
- All five system checks report failure.
- Resource utilization data is reported as unavailable.
- The framework completes without crashing.
- A test report is generated.

### TC-005: Invalid Scenario Selection

**Objective:** Verify that the simulator handles invalid user input.

**Procedure:**
1. Run simulator.py.
2. Enter an invalid scenario selection.
3. Run main.py.

**Expected Results:**
- The simulator defaults to the healthy system scenario.
- Total passed: 5
- Total failed: 0

### TC-006: Report Generation

**Objective:** Verify the accuracy and preservation of test reports.

**Procedure:**
1. Execute multiple test scenarios at least one second apart.
2. Open the reports directory.
3. Compare generated reports with terminal output.

**Expected Results:**
- Each execution generates a timestamped report.
- Previous reports are preserved.
- Individual test results match the terminal output.
- Resource utilization values and thresholds are recorded.
- Test summary counts are accurate.

## 5. Test Execution Record

| Test Case | Expected Outcome | Actual Outcome | Status |
|---|---|---|---|
| TC-001 | 5 passed, 0 failed | 5 passed, 0 failed | PASS |
| TC-002 | 2 passed, 3 failed | 2 passed, 3 failed | PASS |
| TC-003 | 0 passed, 5 failed | 0 passed, 5 failed | PASS |
| TC-004 | Graceful failure | 0 passed, 5 failed; no crash; report generated | PASS |
| TC-005 | Defaults to healthy | Defaulted to healthy; 5 passed, 0 failed | PASS |
| TC-006 | Accurate reports | Five timestamped reports preserved; measurements and counts matched | PASS |

## 6. Execution Notes

- Executed on December 26, 2026, using Python 3.13.5 on Linux.
- Port 8080 was occupied in the test environment. Temporary copies used port 47341 instead; localhost proxy bypass was configured. Uploaded originals were unchanged.
- All six documented cases passed under this configuration.
- Runs were spaced apart to avoid timestamp collisions. Malformed successful API responses and exact threshold boundaries were not independently tested.
