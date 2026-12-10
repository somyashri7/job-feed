"""GET /jobs?city=Pune&q=analyst[&fresher_only=false]  ->  JSON list, newest first."""
from pathlib import Path
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

DATA = Path(__file__).parent / "data" / "jobs.json"   # absolute path, works from any folder


def create_app(jobs=None):
    app = Flask(__name__)
    all_jobs = jobs if jobs is not None else load(str(DATA))

    @app.get("/")
    def index():
        return jsonify(message="Job feed API. Try /jobs?city=Pune&q=analyst",
                       endpoints=["/jobs", "/health"])

    @app.get("/jobs")
    def jobs_endpoint():
        fresher_only = request.args.get("fresher_only", "true").lower() not in ("false", "0", "no")
        return jsonify(search(all_jobs,
                              city=request.args.get("city"),
                              role_contains=request.args.get("q"),
                              fresher_only=fresher_only))

    @app.get("/health")
    def health():
        return jsonify(status="ok")

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
