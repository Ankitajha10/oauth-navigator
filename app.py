"""Optional local Flask server; the hosted version runs the same retrieval logic in a Worker."""
from flask import Flask, jsonify, request, send_file
from pathlib import Path
import json
import subprocess
app = Flask(__name__)
ROOT = Path(__file__).resolve().parent

@app.get("/")
def home():
    return send_file(ROOT / "src/index.html")

@app.get("/api/guides")
def guides():
    return jsonify(json.loads((ROOT / "src/guides.json").read_text()))

@app.get("/api/research")
def research():
    query = request.args.get("q", "").strip()
    if not query or len(query) > 180:
        return jsonify(error="Enter an app name or website."), 400
    try:
        result = subprocess.run(["node", str(ROOT / "scripts/research-cli.mjs")], input=query,
                                text=True, capture_output=True, timeout=45, check=True)
        return jsonify(json.loads(result.stdout))
    except (subprocess.SubprocessError, ValueError, OSError):
        return jsonify(error="Research failed; try an official documentation URL."), 502

if __name__ == "__main__":
    app.run(port=5000)
