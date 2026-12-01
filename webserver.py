import http.server
import socketserver
import platform

PORT = 8000

class MyHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        html = f"""
        <html>
        <head>
            <title>Laptop Specifications</title>
        </head>
        <body>
            <h1>My Laptop Specifications</h1>
            <p>Processor: {platform.processor()}</p>
            <p>Operating System: {platform.system()}</p>
            <p>Version: {platform.version()}</p>
            <p>Machine: {platform.machine()}</p>
            <p>Computer Name: {platform.node()}</p>
        </body>
        </html>
        """

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(html.encode())

with socketserver.TCPServer(("", PORT), MyHandler) as server:
    print("Server running at http://127.0.0.1:8000")
    server.serve_forever()