"""
Tugas 12 - Aplikasi Flask sederhana untuk dideploy ke platform PaaS.
"""

import os
from datetime import datetime, timedelta, timezone

from flask import Flask, jsonify

app = Flask(__name__)

NAMA_KELOMPOK = "Kelompok 5"
WIB = timezone(timedelta(hours=7))  # server PaaS umumnya memakai UTC


@app.route("/")
def index():
    waktu = datetime.now(WIB).strftime("%d-%m-%Y %H:%M:%S WIB")
    return f"<h1>FoodGo - {NAMA_KELOMPOK}</h1><p>Waktu server: {waktu}</p>"


@app.route("/health")
def health():
    return jsonify({"status": "ok", "timestamp": datetime.now(WIB).isoformat()})


if __name__ == "__main__":
    # Platform PaaS umumnya menyediakan PORT lewat environment variable.
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
