from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import requests

app = Flask(__name__)
CORS(app)

ORS_BASE = os.getenv("ORS_BASE", "http://localhost:8080/ors/v2")

@app.route("/health")
def health():
    return {"status": "ok"}

@app.route("/route", methods=["POST"])
def route_request():
    data = request.get_json()
    # mock behaviour if ORS unavailable:
    start = data.get("start")
    end = data.get("end")
    return jsonify({
        "type": "FeatureCollection",
        "features": [{
            "type": "Feature",
            "geometry": {"type": "LineString", "coordinates": [start, end]},
            "properties": {"note": "Mock route"}
        }]
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
