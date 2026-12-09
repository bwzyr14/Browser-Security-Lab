
from flask import Flask, jsonify, request, send_from_directory
from datetime import datetime, timezone
from pathlib import Path
import json

app = Flask(__name__)

# مجلد المشروع
BASE_DIR = Path(__file__).resolve().parent


# الصفحة الرئيسية
@app.route("/")
def home():
    return send_from_directory(BASE_DIR, "index.html")


# تقديم ملفات CSS و JavaScript
@app.route("/<path:filename>")
def frontend(filename):
    return send_from_directory(BASE_DIR, filename)


# اختبار عمل API
@app.route("/api/test", methods=["GET"])
def test():
    return jsonify({
        "result": "success",
        "server": "Kali Linux",
        "message": "API is working"
    })


# استقبال نتائج الاختبار التجريبية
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

    results_file = BASE_DIR / "results.jsonl"

    with open(results_file, "a", encoding="utf-8") as file:
        file.write(
            json.dumps(record, ensure_ascii=False) + "\n"
        )

    print("[+] New test result received")

    return jsonify({
        "status": "success",
        "message": "Result saved"
    }), 201


# تشغيل الخادم
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
