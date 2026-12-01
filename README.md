<<<<<<< HEAD
# EX01 - Developing a Simple Webserver

## AIM:
To develop a simple webserver to serve HTML pages and display the list of protocols in TCP/IP Protocol Suite.

## DESIGN STEPS:
1. Create HTML content.
2. Design the webserver workflow.
3. Implement using Python.
4. Import necessary modules.
5. Define a custom request handler.
6. Start an HTTP server on port 8000.
7. Run the Python script.
8. Serve the HTML page.
9. Check the server response.
10. Open the browser using http://127.0.0.1:8000.

## PROGRAM:
```
webserver.py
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
```

## OUTPUT:
![alt text](<Screenshot 2026-12-01 223529.png>)

## RESULT:
Thus, the Simple Web Server was successfully implemented using Python.
=======
# EX01 Developing a Simple Webserver
## Date:

## AIM:
To develop a simple webserver to serve html pages and display the Device Specifications of your Laptop.

## DESIGN STEPS:
### Step 1: 
HTML content creation.

### Step 2:
Design of webserver workflow.

### Step 3:
Implementation using Python code.

### Step 4:
Import the necessary modules.

### Step 5:
Define a custom request handler.

### Step 6:
Start an HTTP server on a specific port.

### Step 7:
Run the Python script to serve web pages.

### Step 8:
Serve the HTML pages.

### Step 9:
Start the server script and check for errors.

### Step 10:
Open a browser and navigate to http://127.0.0.1:8000 (or the assigned port).

## PROGRAM:


## OUTPUT:


## RESULT:
The program for implementing simple webserver is executed successfully.
>>>>>>> 4611a2542547c5704883d7f60b2853e99dd144a4
