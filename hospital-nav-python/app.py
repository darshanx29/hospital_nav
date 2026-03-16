import os
from flask import Flask, jsonify
from flask_cors import CORS

from routes.navigation import nav_bp
from routes.equipment  import equip_bp
from routes.qr         import qr_bp

app = Flask(__name__)
CORS(app)

# ── Register blueprints ──────────────────────────────────────
app.register_blueprint(nav_bp,   url_prefix="/api")
app.register_blueprint(equip_bp, url_prefix="/api/equipment")
app.register_blueprint(qr_bp,    url_prefix="/api/qr")


# ── Health check ─────────────────────────────────────────────
@app.get("/health")
def health():
    from datetime import datetime
    return jsonify({"status": "ok", "service": "Hospital Navigation API", "timestamp": datetime.utcnow().isoformat()})


# ── API index / docs ─────────────────────────────────────────
@app.get("/api")
def api_docs():
    return jsonify({
        "service": "🏥 Hospital Navigation API (Python/Flask)",
        "version": "1.0.0",
        "endpoints": {
            "navigation": {
                "GET /api/stations":                       "List all QR stations",
                "GET /api/stations/<id>":                  "Station info + available destinations",
                "GET /api/destinations":                   "List all navigable destinations",
                "GET /api/navigate?from=entrance&to=radiology": "Step-by-step photo directions",
            },
            "equipment": {
                "GET /api/equipment":                      "List all equipment (filter: ?type=wheelchair&available=true&floor=2)",
                "GET /api/equipment/<id>":                 "Get a single item",
                "PUT /api/equipment/<id>/location":        "[Staff] Update equipment location",
                "POST /api/equipment":                     "[Staff] Add new equipment",
                "DELETE /api/equipment/<id>":              "[Staff] Remove equipment",
            },
            "qr_codes": {
                "GET /api/qr":                             "Generate QR codes for all stations",
                "GET /api/qr/<station_id>":                "QR for one station (base64 JSON)",
                "GET /api/qr/<station_id>?format=png":     "QR as PNG image",
            },
        },
        "staff_auth":        "Header: X-Staff-Key: hospital-staff-2024",
        "available_stations": ["entrance", "pharmacy", "lab"],
        "sample_routes": [
            "entrance→radiology",
            "entrance→pharmacy",
            "entrance→lab",
            "pharmacy→radiology",
            "lab→pharmacy",
        ],
    })


# ── 404 handler ──────────────────────────────────────────────
@app.errorhandler(404)
def not_found(e):
    return jsonify({"success": False, "message": "Route not found. Visit /api for docs."}), 404


# ── 500 handler ──────────────────────────────────────────────
@app.errorhandler(Exception)
def server_error(e):
    app.logger.error(f"Unhandled error: {e}")
    return jsonify({"success": False, "message": "Internal server error"}), 500


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    print(f"\n🏥  Hospital Navigation API → http://localhost:{port}")
    print(f"📖  API docs              → http://localhost:{port}/api")
    print(f"❤️   Health check          → http://localhost:{port}/health\n")
    app.run(host="0.0.0.0", port=port, debug=os.getenv("FLASK_DEBUG", "false").lower() == "true")
