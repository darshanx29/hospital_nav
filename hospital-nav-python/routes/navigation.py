from flask import Blueprint, jsonify, request
from data.store import stations, destinations, routes

nav_bp = Blueprint("navigation", __name__)


@nav_bp.get("/stations")
def get_all_stations():
    return jsonify({"success": True, "data": list(stations.values())})


@nav_bp.get("/stations/<station_id>")
def get_station(station_id):
    station = stations.get(station_id)
    if not station:
        return jsonify({"success": False, "message": "Station not found"}), 404
    return jsonify({
        "success": True,
        "data": {
            "station": station,
            "destinations": list(destinations.values()),
        },
    })


@nav_bp.get("/destinations")
def get_all_destinations():
    return jsonify({"success": True, "data": list(destinations.values())})


@nav_bp.get("/navigate")
def get_directions():
    from_id = request.args.get("from")
    to_id   = request.args.get("to")

    if not from_id or not to_id:
        return jsonify({"success": False, "message": "Both 'from' and 'to' query params are required"}), 400

    key   = f"{from_id}→{to_id}"
    route = routes.get(key)

    if not route:
        available = [k.split("→")[1] for k in routes if k.startswith(f"{from_id}→")]
        return jsonify({
            "success": False,
            "message": f"No direct route found from '{from_id}' to '{to_id}'.",
            "available_destinations_from": available,
        }), 404

    return jsonify({
        "success": True,
        "data": {
            "from":              stations.get(from_id, {"id": from_id}),
            "to":                destinations.get(to_id, {"id": to_id}),
            "estimated_minutes": route["estimatedMinutes"],
            "total_steps":       len(route["steps"]),
            "steps":             route["steps"],
        },
    })
