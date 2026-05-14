from flask import Flask, Response
import os
import requests

app = Flask(__name__)

LOG_FILE = "/app/logs/access.log"
APP_SERVICE_URL = os.environ.get("APP_SERVICE_URL", "http://localhost:5000")

@app.route("/")
def index():
    return """
    <html>
    <head>
        <title>Registro de accesos</title>
        <meta http-equiv="refresh" content="10">
        <style>
            body { font-family: monospace; background: #1e1e1e; color: #d4d4d4; padding: 2rem; }
            h1   { color: #4ec9b0; }
            pre  { background: #252526; padding: 1rem; border-radius: 6px;
                   white-space: pre-wrap; word-break: break-all; }
            a    { color: #9cdcfe; }
        </style>
    </head>
    <body>
        <h1>Registro de accesos</h1>
        <p>Versión RAW: <a href="/logs">GET /logs (raw)</a></p>
        <pre id="log">(cargando...)</pre>
        <script>
            fetch("/logs").then(r => r.text()).then(t => {
                document.getElementById("log").textContent = t || "(log vacio)";
            });
        </script>
    </body>
    </html>
    """


@app.route("/logs")
def get_logs():
    try:
        requests.post(f"{APP_SERVICE_URL}/register", timeout=3)
    except requests.RequestException as e:
        print(f"Warning: no se pudo registrar el acceso: {e}", flush=True)

    if not os.path.exists(LOG_FILE):
        return Response("Log file not found.\n", mimetype="text/plain", status=404)
    with open(LOG_FILE, "r") as f:
        content = f.read()
    return Response(content, mimetype="text/plain")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)