from flask import Flask, request, jsonify
from orchestrator import run_pipeline
import traceback
import threading

app = Flask(__name__)

# GLOBAL LOCK → ensures only ONE request runs at a time
pipeline_lock = threading.Lock()


@app.route("/run_pipeline", methods=["POST"])
def run_pipeline_api():
    with pipeline_lock:   # <<< This prevents Elasticsearch overload
        try:
            data = request.get_json()
            if not data or "query" not in data:
                return jsonify({
                    "error": "Missing 'query' in request body."
                }), 400

            query = data["query"]

            print("\n🔎 Searching FormD + ADV...")

            # MAIN PIPELINE EXECUTION
            result = run_pipeline(query)

            return jsonify({
                "query": query,
                "result": result
            }), 200

        except Exception as e:
            print("\n🔥 ERROR INSIDE API SERVER:")
            print(traceback.format_exc())
            print("========================================\n")
            return jsonify({
                "error": "Pipeline failure",
                "details": str(e)
            }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
ç