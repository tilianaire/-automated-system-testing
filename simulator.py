from http.server import HTTPServer, BaseHTTPRequestHandler
import json


class SystemHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        # check the requested endpoint
        if self.path == "/health":
            response = {
                "status": "healthy"
            }
            status_code = 200

        elif self.path == "/database":
            response = {
                "connected": True
            }
            status_code = 200

        elif self.path == "/metrics":
            response = {
                "cpu_percent": 25,
                "memory_percent": 40,
                "disk_percent": 50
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