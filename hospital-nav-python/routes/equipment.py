import os
import uuid
from datetime import datetime
from functools import wraps

from flask import Blueprint, jsonify, request
from data.store import equipment

equip_bp = Blueprint("equipment", __name__)

STAFF_KEY = os.getenv("STAFF_KEY", "hospital-staff-2024")


# ── Staff-only decorator ─────────────────────────────────────
def staff_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        key = request.headers.get("X-Staff-Key")
        if not key or key != STAFF_KEY:
            return jsonify({
                "success": False,
                "message": "Unauthorized. Staff access required. Send 'X-Staff-Key' header.",
            }), 401
        return f(*args, **kwargs)
    return wrapper


# ── GET /api/equipment ───────────────────────────────────────
@equip_bp.get("/")
def get_all_equipment():
    items = list(equipment.values())

    eq_type   = request.args.get("type")
    available = request.args.get("available")
    floor     = request.args.get("floor")

    if eq_type:
        items = [e for e in items if e["type"] == eq_type]
    if available is not None:
        flag  = available.lower() == "true"
        items = [e for e in items if e["available"] == flag]
    if floor is not None:
        items = [e for e in items if e["floor"] == int(floor)]

    return jsonify({"success": True, "total": len(items), "data": items})


# ── GET /api/equipment/<id> ──────────────────────────────────
@equip_bp.get("/<item_id>")
def get_equipment(item_id):
    item = equipment.get(item_id)
    if not item:
        return jsonify({"success": False, "message": "Equipment not found"}), 404
    return jsonify({"success": True, "data": item})


# ── PUT /api/equipment/<id>/location  [Staff] ────────────────
@equip_bp.put("/<item_id>/location")
@staff_required
def update_location(item_id):
    item = equipment.get(item_id)
    if not item:
        return jsonify({"success": False, "message": "Equipment not found"}), 404

    body = request.get_json(silent=True) or {}
    location   = body.get("location")
    updated_by = body.get("updated_by")

    if not location or not updated_by:
        return jsonify({"success": False, "message": "'location' and 'updated_by' are required"}), 400

    item["location"]   = location
    item["updated_by"] = updated_by
    item["updated_at"] = datetime.utcnow().isoformat()
    if "floor"     in body: item["floor"]     = int(body["floor"])
    if "available" in body: item["available"] = bool(body["available"])

    return jsonify({"success": True, "message": "Equipment location updated", "data": item})


# ── POST /api/equipment  [Staff] ─────────────────────────────
@equip_bp.post("/")
@staff_required
def add_equipment():
    body = request.get_json(silent=True) or {}
    name       = body.get("name")
    eq_type    = body.get("type")
    location   = body.get("location")
    updated_by = body.get("updated_by")

    if not all([name, eq_type, location, updated_by]):
        return jsonify({"success": False, "message": "'name', 'type', 'location', 'updated_by' are required"}), 400

    new_id   = f"{eq_type}_{uuid.uuid4().hex[:6]}"
    new_item = {
        "id":         new_id,
        "name":       name,
        "type":       eq_type,
        "icon":       body.get("icon", "🏥"),
        "location":   location,
        "floor":      int(body.get("floor", 0)),
        "updated_by": updated_by,
        "updated_at": datetime.utcnow().isoformat(),
        "available":  True,
    }
    equipment[new_id] = new_item
    return jsonify({"success": True, "message": "Equipment added", "data": new_item}), 201


# ── DELETE /api/equipment/<id>  [Staff] ──────────────────────
@equip_bp.delete("/<item_id>")
@staff_required
def delete_equipment(item_id):
    if item_id not in equipment:
        return jsonify({"success": False, "message": "Equipment not found"}), 404
    del equipment[item_id]
    return jsonify({"success": True, "message": "Equipment removed"})
