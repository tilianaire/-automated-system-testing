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
    else:
        print("FAIL: System is unhealthy")

def check_database():
    status_code, data = get_system_data("/database")

    if status_code == 200 and data["connected"] == True:
        print("PASS: Database is connected")
    else:
        print("FAIL: Database is disconnected")

def check_metrics():
    status_code, data = get_system_data("/metrics")

    if status_code != 200:
        print("FAIL: Unable to retrieve system metrics")
        return

    cpu = data["cpu_percent"]
    memory = data["memory_percent"]
    disk = data["disk_percent"]
        
    if cpu <= 85:
        print("PASS: CPU utilization is acceptable")
    else:
        print("FAIL: CPU utilization is too high")
    
    if memory <= 85:
        print("PASS: Memory utilization is acceptable")
    else:
        print("FAIL: Memory utilization is too high")

    if disk <= 90:
        print("PASS: Disk utilization is acceptable")
    else:
        print("FAIL: Disk utilization is too high")
