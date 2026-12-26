from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import random


print("Select a system scenario: ")
print(" 1. Healthy system")
print(" 2. Degraded system")
print(" 3. System Outage")

selection = input("Enter your selection: ").strip().lower()

if selection in ("1", "healthy", "healthy system"):
    print("Simulating a healthy system...")
    status = "healthy"
    connected = True
    cpu = random.randint(5, 85)
    memory = random.randint(5, 85)
    disk = random.randint(5, 90)

elif selection in ("2", "degraded", "degraded system"):
    print("Simulating a degraded system...")
    status = "degraded"
    connected = True
    cpu = random.randint(86, 100)
    memory = random.randint(86, 100)
    disk = random.randint(5, 90)

elif selection in ("3", "outage", "system outage"):
    print("Simulating a system outage...")
    status = "unhealthy"
    connected = False
    cpu = random.randint(86, 100)
    memory = random.randint(86, 100)
    disk = random.randint(91, 100)
else:
    print("Invalid selection. Defaulting to healthy system...")
    status = "healthy"
    connected = True
    cpu = random.randint(5, 85)
    memory = random.randint(5, 85)
    disk = random.randint(5, 90)



class SystemHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        # check the requested endpoint
        if self.path == "/health":
            response = {
                "status": status
            }
            status_code = 200

        elif self.path == "/database":
            response = {
                "connected": connected
            }
            status_code = 200

        elif self.path == "/metrics":
            response = {
                "cpu_percent": cpu,
                "memory_percent": memory,
                "disk_percent": disk
            }
            status_code = 200

        else:
            response = {
                "error": "Endpoint not found"
            }
            status_code = 404

        # send the response back to the client
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()

        self.wfile.write(json.dumps(response).encode("utf-8"))


def run_server():
    server = HTTPServer(("127.0.0.1", 8080), SystemHandler)

    print("Server running on port 8080...")

    server.serve_forever()


if __name__ == "__main__":
    run_server()