from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
import json
import os

HOST = "0.0.0.0"
PORT = 8000
OLLAMA_URL = "http://127.0.0.1:11434/api/chat"
MODEL = "qwen2.5:0.5b"

class Handler(BaseHTTPRequestHandler):
    def send_json(self, status, data):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            try:
                with open("index.html", "rb") as f:
                    body = f.read()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            except FileNotFoundError:
                self.send_error(404, "index.html not found")
        elif self.path == "/health":
            self.send_json(200, {"status": "ok", "model": MODEL})
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path != "/api/chat":
            self.send_error(404)
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
            messages = payload.get("messages", [])
            if not messages:
                self.send_json(400, {"error": "No messages provided"})
                return

            ollama_payload = {
                "model": MODEL,
                "messages": messages,
                "stream": False,
                "options": {"temperature": 0.7}
            }
            req = Request(
                OLLAMA_URL,
                data=json.dumps(ollama_payload).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST"
            )
            with urlopen(req, timeout=180) as response:
                result = json.loads(response.read().decode("utf-8"))
            answer = result.get("message", {}).get("content", "")
            self.send_json(200, {"reply": answer})
        except HTTPError as e:
            detail = e.read().decode("utf-8", errors="replace")
            self.send_json(502, {"error": "Ollama error: " + detail})
        except URLError:
            self.send_json(503, {
                "error": "Ollama connect nahi ho raha. Check karo Ollama installed aur running hai."
            })
        except Exception as e:
            self.send_json(500, {"error": str(e)})

if __name__ == "__main__":
    print("PocketAI server starting...")
    print("Open on this laptop: http://localhost:8000")
    print("Mobile on same Wi-Fi/hotspot: http://<LAPTOP-IP>:8000")
    print("Model expected:", MODEL)
    ThreadingHTTPServer((HOST, PORT), Handler).serve_forever()
