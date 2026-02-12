import http.server
import socketserver
import urllib.parse
import os
import sys

# Define PORT correctly as integer
PORT = 3000
DIRECTORY = "public"

class CTFHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        # Serve files from the 'public' directory
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def do_GET(self):
        # 1. WAF Simulation: Extremely Strict Blocking
        req_path = self.path
        first_decode = urllib.parse.unquote(req_path)
        second_decode = urllib.parse.unquote(first_decode)
        
        # Block if /admin appears in any of the first two decodes
        # This stops experts who only use Double Encoding
        if (req_path.startswith('/admin') or 
            first_decode.startswith('/admin') or 
            second_decode.startswith('/admin')):
            
            self.send_response(403)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(b"""
                <html>
                <body style="background:black; color:red; display:flex; justify-content:center; align-items:center; height:100vh; font-family:monospace; text-align:center;">
                    <div>
                        <h1>403 Forbidden - WAF Level 9</h1>
                        <p>Yov! Inga Double Encoding la velaiku aagadhu! (Double encoding won't work here!)</p>
                        <p>Nee innum periya hacker ah vara num machan.</p>
                        <hr style="border-color: #333">
                        <p style="font-size:0.8rem; color:#555">Hint: Try deeper... and don't forget your ID card (Header).</p>
                    </div>
                </body>
                </html>
            """)
            return

        # 2. Fake 404 for /login (Contains the hidden hint in source)
        if req_path == '/login' or req_path == '/login/':
            # We add a secret hint in the response headers or comments
            try:
                with open(os.path.join(DIRECTORY, "404.html"), 'r') as f:
                    content = f.read()
                    # Inject a hidden comment for the hacker to find
                    secret_hint = "\n<!-- SECRET: Machane! Access pannanum na 'X-Machan-Secret: thiruppu-kannadi' header venum! -->"
                    content = content.replace("</body>", secret_hint + "</body>")
                    
                    self.send_response(404)
                    self.send_header("Content-type", "text/html")
                    self.end_headers()
                    self.wfile.write(content.encode())
            except Exception:
                self.send_error(404, "File not found")
            return

        # 3. TRIPLE ENCODE BYPASS + CUSTOM HEADER
        try:
            # Triple decode check
            third_decode = urllib.parse.unquote(second_decode)
            
            # Check for specific path AND secret header
            secret_header = self.headers.get('X-Machan-Secret')
            
            if (third_decode == '/admin' or third_decode == '/admin/') and secret_header == 'thiruppu-kannadi':
                self.send_response(200)
                self.send_header("Content-type", "text/html")
                self.end_headers()
                self.wfile.write(b"""
                    <!DOCTYPE html>
                    <html lang="en">
                    <head>
                        <meta charset="UTF-8">
                        <title>Super Admin Panel - Legend Only</title>
                        <link rel="stylesheet" href="/style.css">
                    </head>
                    <body>
                        <div class="container">
                            <h1>MACHAN! NEE LEGEND DA!</h1>
                            <p>You bypassed Triple Encoding AND found the secret header!</p>
                            <div class="meme-card success-card" style="border: 5px solid #4ade80;">
                                <p>"Indha ulagame unna paathu viyarkum!"</p>
                                <button id="flagBtn" class="meme-btn" onclick="revealFlag()">Machan Find Pannita</button>
                                <div id="flagContainer" style="display:none; margin-top:20px;">
                                    <code class="flag" style="font-size:2rem; color:#4ade80;">memes{legendary_triple_encode_master}</code>
                                </div>
                            </div>
                        </div>
                        <script>
                            function revealFlag() {
                                document.getElementById('flagContainer').style.display = 'block';
                                alert("Semma Machan! Flag is reveal-u!");
                            }
                        </script>
                    </body>
                    </html>
                """)
                return
            elif (third_decode == '/admin' or third_decode == '/admin/'):
                # Right path, but missing the secret header
                self.send_response(401)
                self.send_header("Content-type", "text/html")
                self.end_headers()
                self.wfile.write(b"<h1>401 Unauthorized</h1><p>Path correct, but Header enga machan? Check the source code carefully!</p>")
                return

        except Exception:
            pass

        # 4. Default Static File Serving
        super().do_GET()

if __name__ == "__main__":
    # Ensure we are in the directory containing this script so 'public' is found
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PORT), CTFHandler) as httpd:
        print(f"Serving at http://localhost:{PORT}")
        print("Press Ctrl+C to stop")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down server...")
            httpd.server_close()
