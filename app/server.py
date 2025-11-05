from http.server import BaseHTTPRequestHandler, HTTPServer
from app.router import handle_request

class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        handle_request(self)

    def do_POST(self):
        handle_request(self)

def run_server():
    server = HTTPServer(("localhost", 8080), RequestHandler)
    server.serve_forever()
