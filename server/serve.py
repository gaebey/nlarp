import asyncio
import http.server as server
from http.server import BaseHTTPRequestHandler, HTTPServer


class HTTPHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()

        self.wfile.write(b"Hello from nlarp!")

async def init(address):
    serve = HTTPServer(server_address=address, RequestHandlerClass=HTTPHandler)
    serve.serve_forever()

async def run(args):
    print('starting...')

    server_address = ("0.0.0.0", 8080)
    asyncio.create_task(init(server_address))

    print("server started on: " + server_address[0] + ". Listening on port: " + str(server_address[1]))
