import os
from checks import check_health, check_database, check_metrics
from datetime import datetime


def main():

    test_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("Automated System Testing Framework")
    print(f"Test Started: {test_time}", "Local")
    print("----------------------------------")

    health_passed = check_health()
    database_passed = check_database()
    cpu_passed, memory_passed, disk_passed, cpu, memory, disk = check_metrics()

    results = [
        health_passed,
        database_passed,
        cpu_passed,
        memory_passed,
        disk_passed
    ]

    total_tests = len(results)
    passed_tests = results.count(True)
    failed_tests = results.count(False)

    print("----------------------------------")
    print("Testing complete")
    print(f"Total tests: {total_tests}")
    print(f"Passed tests: {passed_tests}")
    print(f"Failed tests: {failed_tests}")

    os.makedirs("reports", exist_ok=True)
    filename = datetime.now().strftime("reports/test_report_%Y-%m-%d_%H-%M-%S.txt")

    with open(filename, "w") as file:
        file.write("Automated System Testing Report\n")
        file.write(f"Test Started: {test_time} Local\n")
        file.write("----------------------------------\n")

        file.write(f"System health: {'PASS' if health_passed else 'FAIL'}\n")
        file.write(f"Database connectivity: {'PASS' if database_passed else 'FAIL'}\n")

        if cpu is not None:
            file.write(f"CPU utilization: {'PASS' if cpu_passed else 'FAIL'} ({cpu}%), Maximum: 85%\n")
            file.write(f"Memory utilization: {'PASS' if memory_passed else 'FAIL'} ({memory}%), Maximum: 85%\n")
            file.write(f"Disk utilization: {'PASS' if disk_passed else 'FAIL'} ({disk}%), Maximum: 90%\n")
        else:
            file.write("CPU utilization: FAIL - Data unavailable\n")
            file.write("Memory utilization: FAIL - Data unavailable\n")
            file.write("Disk utilization: FAIL - Data unavailable\n")

        file.write("----------------------------------\n")
        file.write(f"Total tests: {total_tests}\n")
        file.write(f"Passed tests: {passed_tests}\n")
        file.write(f"Failed tests: {failed_tests}\n")

    print(f"Test report saved to {filename}")


if __name__ == "__main__":
    main()
