
from pathlib import Path

from flask import Flask, jsonify, request

from jobfeed.feed import load, search

app = Flask(__name__)

# Locate jobs.json relative to this file
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "jobs.json"


@app.route("/jobs", methods=["GET"])
def get_jobs():
    city = request.args.get("city")
    role = request.args.get("q")

    fresher_param = request.args.get("fresher_only", "true").strip().lower()

    if fresher_param not in ("true", "false"):
        return jsonify({
            "error": "fresher_only must be true or false"
        }), 400

    fresher_only = fresher_param == "true"

    jobs = load(str(DATA_FILE))

    results = search(
        jobs,
        city=city,
        role_contains=role,
        fresher_only=fresher_only
    )

    return jsonify(results)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
