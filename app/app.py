import datetime
import os
from flask import Flask, jsonify

app = Flask(__name__)

LOG_DIR = "/app/logs"
LOG_FILE = os.path.join(LOG_DIR, "access.log")

os.makedirs(LOG_DIR, exist_ok=True)


def register_access():
    """Escribe una línea de acceso en el log y la devuelve."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{timestamp}] Se registró un nuevo acceso\n"
    with open(LOG_FILE, "a") as f:
        f.write(entry)
    return entry.strip()


@app.route("/register", methods=["POST"])
def register():
    """Endpoint que registra un acceso y devuelve la entrada."""
    entry = register_access()
    return jsonify({"entry": entry}), 201


@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)