from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = 8080
BODY = b"Docker web app is running\n"


class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/":
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(BODY)))
        self.end_headers()
        self.wfile.write(BODY)


if __name__ == "__main__":
    with ThreadingHTTPServer(("0.0.0.0", PORT), RequestHandler) as server:
        print(f"Server listening on port {PORT}", flush=True)
        server.serve_forever()
