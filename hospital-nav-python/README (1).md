# 🏥 Hospital Navigation — Python/Flask Backend

A Python/Flask backend for the **Hospital Navigation QR-to-Path Web App** using a **Landmark-Sequence** approach.

---

## 🚀 Quick Start

```bash
pip install -r requirements.txt
python app.py
```

Server starts at: `http://localhost:5000`  
API docs at: `http://localhost:5000/api`

---

## 📁 Project Structure

```
hospital-nav-python/
├── app.py                  # Flask entry point — registers blueprints
├── requirements.txt
├── .env                    # Config (PORT, STAFF_KEY, FRONTEND_URL)
├── data/
│   └── store.py            # In-memory data: stations, routes, equipment
└── routes/
    ├── navigation.py       # Patient navigation blueprint
    ├── equipment.py        # Staff equipment blueprint
    └── qr.py               # QR code generation blueprint
```

---

## 🔌 API Reference

### Navigation (Patient-facing)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/stations` | List all QR scan stations |
| GET | `/api/stations/<id>` | Station info + available destinations |
| GET | `/api/destinations` | All navigable destinations |
| GET | `/api/navigate?from=entrance&to=radiology` | Step-by-step landmark directions |

**Example response — `/api/navigate?from=entrance&to=radiology`:**
```json
{
  "success": true,
  "data": {
    "from": { "id": "entrance", "name": "Main Entrance", "floor": 0 },
    "to":   { "id": "radiology", "name": "Radiology", "floor": 2 },
    "estimated_minutes": 4,
    "total_steps": 5,
    "steps": [
      {
        "id": 1,
        "instruction": "Walk past the Reception desk straight ahead.",
        "imageLabel": "Reception desk with blue signage",
        "icon": "🚶",
        "landmark": "Reception Desk"
      }
    ]
  }
}
```

---

### Equipment — Staff Mode

All write operations require header: `X-Staff-Key: hospital-staff-2024`

| Method | Endpoint | Access | Description |
|--------|----------|--------|-------------|
| GET | `/api/equipment` | Public | List all (filter: `?type=wheelchair&available=true&floor=2`) |
| GET | `/api/equipment/<id>` | Public | Single item |
| PUT | `/api/equipment/<id>/location` | Staff | Update location |
| POST | `/api/equipment` | Staff | Add new item |
| DELETE | `/api/equipment/<id>` | Staff | Remove item |

**Update location (Staff):**
```bash
curl -X PUT http://localhost:5000/api/equipment/wheelchair_01/location \
  -H "Content-Type: application/json" \
  -H "X-Staff-Key: hospital-staff-2024" \
  -d '{"location": "Floor 2 - Radiology Waiting", "floor": 2, "updated_by": "Nurse Anita", "available": true}'
```

---

### QR Code Generation

| Method | Endpoint | Output |
|--------|----------|--------|
| GET | `/api/qr` | All station QR codes (base64 JSON) |
| GET | `/api/qr/<station_id>` | Single QR (base64 JSON) |
| GET | `/api/qr/<station_id>?format=png` | PNG image (print-ready) |

---

## ⚙️ Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `PORT` | `5000` | Server port |
| `STAFF_KEY` | `hospital-staff-2024` | Staff authentication key |
| `FRONTEND_URL` | `http://localhost:5000` | Embedded in QR codes |
| `FLASK_DEBUG` | `false` | Enable debug mode |

---

## 🗺️ QR Stations

| ID | Name | Floor |
|----|------|-------|
| `entrance` | Main Entrance | 0 |
| `pharmacy` | Pharmacy | 1 |
| `lab` | Laboratory | 2 |

## 🏁 Pre-built Routes

| From | To | Est. Time |
|------|----|-----------|
| entrance | radiology | 4 min |
| entrance | pharmacy | 2 min |
| entrance | lab | 5 min |
| pharmacy | radiology | 3 min |
| lab | pharmacy | 4 min |

---

## 🔮 Production Tips

- Swap `data/store.py` dicts with **SQLite** (via `flask-sqlalchemy`) or **PostgreSQL**
- Replace `X-Staff-Key` with **JWT** (`PyJWT`)
- Add **Flask-SocketIO** for real-time equipment updates
- Store landmark photos in **AWS S3** or **Cloudinary**, add `image_url` to each route step
- Deploy on **Railway**, **Render**, or **Fly.io**
