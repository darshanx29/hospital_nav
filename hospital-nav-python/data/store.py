from datetime import datetime

# ── Stations (QR Code placement points) ─────────────────────
stations = {
    "entrance": {
        "id": "entrance",
        "name": "Main Entrance",
        "floor": 0,
        "description": "Main hospital entrance near reception",
    },
    "pharmacy": {
        "id": "pharmacy",
        "name": "Pharmacy",
        "floor": 1,
        "description": "Hospital pharmacy on Floor 1",
    },
    "lab": {
        "id": "lab",
        "name": "Laboratory",
        "floor": 2,
        "description": "Pathology & diagnostics lab on Floor 2",
    },
}

# ── Destinations patients can navigate to ───────────────────
destinations = {
    "radiology":  {"id": "radiology",  "name": "Radiology",            "floor": 2},
    "emergency":  {"id": "emergency",  "name": "Emergency Ward",        "floor": 0},
    "icu":        {"id": "icu",        "name": "ICU",                   "floor": 3},
    "pharmacy":   {"id": "pharmacy",   "name": "Pharmacy",              "floor": 1},
    "lab":        {"id": "lab",        "name": "Laboratory",            "floor": 2},
    "opd":        {"id": "opd",        "name": "OPD / Outpatient",      "floor": 1},
    "canteen":    {"id": "canteen",    "name": "Canteen",               "floor": 0},
    "billing":    {"id": "billing",    "name": "Billing / Accounts",    "floor": 0},
    "ward_a":     {"id": "ward_a",     "name": "Ward A (General)",      "floor": 3},
    "ward_b":     {"id": "ward_b",     "name": "Ward B (Surgery)",      "floor": 4},
}

# ── Landmark-sequence routes ─────────────────────────────────
# Each step: instruction, imageLabel, icon, landmark
routes = {
    "entrance→radiology": {
        "from": "entrance", "to": "radiology", "estimatedMinutes": 4,
        "steps": [
            {"id": 1, "instruction": "Walk past the Reception desk straight ahead.",
             "imageLabel": "Reception desk with blue signage", "icon": "🚶", "landmark": "Reception Desk"},
            {"id": 2, "instruction": "Continue down the main corridor and turn LEFT at the green sign.",
             "imageLabel": "Long corridor with green directional sign", "icon": "↙️", "landmark": "Main Corridor"},
            {"id": 3, "instruction": "Take the Lift on your right up to Floor 2. Press button '2'.",
             "imageLabel": "Silver elevator doors with floor indicator", "icon": "🛗", "landmark": "Central Lift"},
            {"id": 4, "instruction": "Exit the lift and look for the Red Door on your right.",
             "imageLabel": "Red door with 'Radiology' sign in white text", "icon": "🚪", "landmark": "Red Door"},
            {"id": 5, "instruction": "Enter through the Red Door — you have reached Radiology. Please check in at the counter.",
             "imageLabel": "Radiology reception counter with staff", "icon": "✅", "landmark": "Radiology Entrance"},
        ],
    },
    "entrance→pharmacy": {
        "from": "entrance", "to": "pharmacy", "estimatedMinutes": 2,
        "steps": [
            {"id": 1, "instruction": "Walk past the Reception desk and turn RIGHT.",
             "imageLabel": "Reception desk — turn right", "icon": "🚶", "landmark": "Reception Desk"},
            {"id": 2, "instruction": "Take the stairs or lift to Floor 1.",
             "imageLabel": "Staircase with 'Floor 1' marking", "icon": "🛗", "landmark": "Staircase"},
            {"id": 3, "instruction": "On Floor 1, follow the yellow line on the floor straight ahead.",
             "imageLabel": "Yellow line on tiled floor", "icon": "🟡", "landmark": "Yellow Line"},
            {"id": 4, "instruction": "You will see the Pharmacy window with an orange sign. You've arrived!",
             "imageLabel": "Pharmacy window with orange sign", "icon": "✅", "landmark": "Pharmacy Counter"},
        ],
    },
    "entrance→lab": {
        "from": "entrance", "to": "lab", "estimatedMinutes": 5,
        "steps": [
            {"id": 1, "instruction": "Walk through the main corridor, keeping the Reception desk to your left.",
             "imageLabel": "Main corridor — reception on left", "icon": "🚶", "landmark": "Reception Desk"},
            {"id": 2, "instruction": "At the end of the corridor, take the Lift to Floor 2.",
             "imageLabel": "Lift lobby at end of corridor", "icon": "🛗", "landmark": "End of Corridor Lift"},
            {"id": 3, "instruction": "Turn left after exiting the lift. Look for the blue 'Lab' sign.",
             "imageLabel": "Blue 'Laboratory' sign on wall", "icon": "↖️", "landmark": "Blue Lab Sign"},
            {"id": 4, "instruction": "Enter through the glass doors. Collect your token number at the counter.",
             "imageLabel": "Glass doors with Lab written above", "icon": "✅", "landmark": "Lab Entrance"},
        ],
    },
    "pharmacy→radiology": {
        "from": "pharmacy", "to": "radiology", "estimatedMinutes": 3,
        "steps": [
            {"id": 1, "instruction": "Exit Pharmacy and turn LEFT into the main corridor.",
             "imageLabel": "Pharmacy exit — corridor turns left", "icon": "↖️", "landmark": "Pharmacy Exit"},
            {"id": 2, "instruction": "Walk to the end of the corridor and take the Lift up to Floor 2.",
             "imageLabel": "Lift at end of corridor — Floor 1", "icon": "🛗", "landmark": "Corridor Lift"},
            {"id": 3, "instruction": "Turn right after the lift. Look for the Red Door straight ahead.",
             "imageLabel": "Corridor with Red Door visible", "icon": "🚪", "landmark": "Red Door"},
            {"id": 4, "instruction": "Enter Radiology. Please check in at the front desk.",
             "imageLabel": "Radiology check-in desk", "icon": "✅", "landmark": "Radiology"},
        ],
    },
    "lab→pharmacy": {
        "from": "lab", "to": "pharmacy", "estimatedMinutes": 4,
        "steps": [
            {"id": 1, "instruction": "Exit the Lab and turn RIGHT towards the lift lobby.",
             "imageLabel": "Lab exit with arrow pointing right", "icon": "↗️", "landmark": "Lab Exit"},
            {"id": 2, "instruction": "Take the Lift down to Floor 1.",
             "imageLabel": "Lift buttons — press Floor 1", "icon": "🛗", "landmark": "Lift"},
            {"id": 3, "instruction": "Follow the yellow floor line on your left to reach the Pharmacy.",
             "imageLabel": "Yellow floor line leading to Pharmacy", "icon": "🟡", "landmark": "Yellow Line"},
            {"id": 4, "instruction": "You have arrived at the Pharmacy.",
             "imageLabel": "Pharmacy counter with orange sign", "icon": "✅", "landmark": "Pharmacy"},
        ],
    },
}

# ── Equipment tracker — Staff Mode ───────────────────────────
equipment = {
    "wheelchair_01": {
        "id": "wheelchair_01", "name": "Wheelchair", "type": "wheelchair", "icon": "♿",
        "location": "Ground Floor — Near Main Entrance", "floor": 0,
        "updated_by": "Nurse Priya", "updated_at": "2024-01-15T09:30:00", "available": True,
    },
    "wheelchair_02": {
        "id": "wheelchair_02", "name": "Wheelchair", "type": "wheelchair", "icon": "♿",
        "location": "Floor 2 — Radiology Waiting Area", "floor": 2,
        "updated_by": "Nurse Anita", "updated_at": "2024-01-15T10:00:00", "available": True,
    },
    "oxygen_01": {
        "id": "oxygen_01", "name": "Oxygen Cylinder", "type": "oxygen", "icon": "🫁",
        "location": "Floor 3 — ICU Corridor", "floor": 3,
        "updated_by": "Dr. Mehta", "updated_at": "2024-01-15T08:45:00", "available": True,
    },
    "oxygen_02": {
        "id": "oxygen_02", "name": "Oxygen Cylinder", "type": "oxygen", "icon": "🫁",
        "location": "Floor 1 — Pharmacy Store Room", "floor": 1,
        "updated_by": "Nurse Raj", "updated_at": "2024-01-15T07:20:00", "available": False,
    },
    "stretcher_01": {
        "id": "stretcher_01", "name": "Stretcher", "type": "stretcher", "icon": "🛏️",
        "location": "Ground Floor — Emergency Bay", "floor": 0,
        "updated_by": "Nurse Singh", "updated_at": "2024-01-15T11:00:00", "available": True,
    },
    "bp_monitor_01": {
        "id": "bp_monitor_01", "name": "BP Monitor", "type": "monitor", "icon": "🩺",
        "location": "Floor 1 — OPD Room 3", "floor": 1,
        "updated_by": "Dr. Sharma", "updated_at": "2024-01-15T09:00:00", "available": True,
    },
}
