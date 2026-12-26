
from urllib.request import urlopen
from urllib.error import URLError, HTTPError
import json


def get_system_data(endpoint):
    url = "http://127.0.0.1:8080" + endpoint

    try:
        with urlopen(url, timeout=5) as response:
            status_code = response.status
            data = json.loads(response.read())

        return status_code, data

    except HTTPError as error:
        return error.code, {}

    except (URLError, TimeoutError, json.JSONDecodeError):
        return 0, {}


def check_health():
    status_code, data = get_system_data("/health")

    if status_code == 200 and data["status"] == "healthy":
        print("PASS: System is healthy")
        return True
    else:
        print("FAIL: System is unhealthy")
        return False


def check_database():
    status_code, data = get_system_data("/database")

    if status_code == 200 and data["connected"] == True:
        print("PASS: Database is connected")
        return True
    else:
        print("FAIL: Database is disconnected")
        return False


def check_metrics():
    status_code, data = get_system_data("/metrics")

    if status_code != 200:
        print("FAIL: Unable to retrieve system metrics")
        return False, False, False, None, None, None

    cpu = data["cpu_percent"]
    memory = data["memory_percent"]
    disk = data["disk_percent"]

    if cpu <= 85:
        print(f"PASS: CPU utilization is acceptable: ({cpu}%), Maximum allowed is 85%")
        cpu_passed = True
    else:
        print(f"FAIL: CPU utilization is too high: ({cpu}%), Maximum allowed is 85%")
        cpu_passed = False

    if memory <= 85:
        print(f"PASS: Memory utilization is acceptable: ({memory}%), Maximum allowed is 85%")
        memory_passed = True
    else:
        print(f"FAIL: Memory utilization is too high: ({memory}%), Maximum allowed is 85%")
        memory_passed = False

    if disk <= 90:
        print(f"PASS: Disk utilization is acceptable: ({disk}%), Maximum allowed is 90%")
        disk_passed = True
    else:
        print(f"FAIL: Disk utilization is too high: ({disk}%), Maximum allowed is 90%")
        disk_passed = False

    return cpu_passed, memory_passed, disk_passed, cpu, memory, disk
