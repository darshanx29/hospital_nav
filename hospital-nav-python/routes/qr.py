import io
import os

import qrcode
from flask import Blueprint, jsonify, request, send_file
from data.store import stations

qr_bp = Blueprint("qr", __name__)


def _make_qr(url: str) -> qrcode.QRCode:
    qr = qrcode.QRCode(version=1, box_size=10, border=2)
    qr.add_data(url)
    qr.make(fit=True)
    return qr


def _base64_data_url(url: str) -> str:
    import base64
    qr  = _make_qr(url)
    img = qr.make_image(fill_color="#1a1a2e", back_color="white")
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    b64 = base64.b64encode(buf.getvalue()).decode()
    return f"data:image/png;base64,{b64}"


# ── GET /api/qr/<station_id>  ────────────────────────────────
@qr_bp.get("/<station_id>")
def generate_qr(station_id):
    station = stations.get(station_id)
    if not station:
        return jsonify({"success": False, "message": "Station not found"}), 404

    base_url = os.getenv("FRONTEND_URL", "http://localhost:5000")
    qr_url   = f"{base_url}/scan?station={station_id}"
    fmt      = request.args.get("format", "base64")

    qr  = _make_qr(qr_url)
    img = qr.make_image(fill_color="#1a1a2e", back_color="white")

    if fmt == "png":
        buf = io.BytesIO()
        img.save(buf, format="PNG")
        buf.seek(0)
        return send_file(buf, mimetype="image/png",
                         download_name=f"qr_{station_id}.png")

    if fmt == "svg":
        svg_img = qr.make_image(image_factory=_svg_factory())
        buf = io.BytesIO()
        svg_img.save(buf)
        buf.seek(0)
        return send_file(buf, mimetype="image/svg+xml")

    # Default — base64 JSON
    return jsonify({
        "success": True,
        "data": {
            "station":           station,
            "qr_url":            qr_url,
            "data_url":          _base64_data_url(qr_url),
            "print_instructions": f"Print and place this QR at: {station['name']} ({station['description']})",
        },
    })


def _svg_factory():
    try:
        from qrcode.image.svg import SvgPathImage
        return SvgPathImage
    except ImportError:
        return None


# ── GET /api/qr  (all stations) ─────────────────────────────
@qr_bp.get("/")
def generate_all_qr():
    base_url = os.getenv("FRONTEND_URL", "http://localhost:5000")
    results  = []
    for sid, station in stations.items():
        qr_url = f"{base_url}/scan?station={sid}"
        results.append({
            "station":  station,
            "qr_url":   qr_url,
            "data_url": _base64_data_url(qr_url),
        })
    return jsonify({"success": True, "total": len(results), "data": results})
