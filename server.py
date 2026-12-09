from flask import Flask, jsonify, request
from datetime import datetime, timezone
import json

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "project": "Browser Security Lab",
        "status": "running"
    })

@app.route("/api/test")
def test():
    return jsonify({
        "result": "success",
        "message": "API is working"
    })

@app.route("/api/results", methods=["POST"])
def receive_results():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid JSON"
        }), 400

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "browser": str(data.get("browser", "Unknown"))[:80],
        "platform": str(data.get("platform", "Unknown"))[:80],
        "camera_permission": str(
            data.get("camera_permission", "Unknown")
        )[:40]
    }

    with open("results.jsonl", "a", encoding="utf-8") as file:
        file.write(json.dumps(record, ensure_ascii=False) + "\n")

    print("[+] New test result received")

    return jsonify({
        "status": "success",
        "message": "Result saved"
    }), 201


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
