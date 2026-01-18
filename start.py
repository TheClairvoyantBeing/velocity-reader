import http.server
import socketserver
import webbrowser
import os
import sys

def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base_path, relative_path)

PORT = 0 # Let the OS choose a free port

# Change working directory to where resources are
os.chdir(resource_path('.'))

Handler = http.server.SimpleHTTPRequestHandler

# Create the server but don't bind yet (we let TCPServer do it with port 0)
with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as httpd:
    port = httpd.server_address[1]
    print(f"Serving at http://localhost:{port}")
    webbrowser.open(f"http://localhost:{port}/index.html")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server.")
