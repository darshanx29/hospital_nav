// ── api.js — shared across all pages ──────────────────────
// Change this to your server IP when deploying
const API_BASE = 'http://10.19.26.211:5000/api';
const STAFF_KEY = 'hospital-staff-2024';

const api = {
  // ── Navigation ───────────────────────────────────────────
  async getStations() {
    const r = await fetch(`${API_BASE}/stations`);
    return r.json();
  },
  async getStation(id) {
    const r = await fetch(`${API_BASE}/stations/${id}`);
    return r.json();
  },
  async getDestinations() {
    const r = await fetch(`${API_BASE}/destinations`);
    return r.json();
  },
  async navigate(from, to) {
    const r = await fetch(`${API_BASE}/navigate?from=${from}&to=${to}`);
    return r.json();
  },

  // ── Equipment ────────────────────────────────────────────
  async getEquipment(filters = {}) {
    const params = new URLSearchParams(filters);
    const r = await fetch(`${API_BASE}/equipment?${params}`);
    return r.json();
  },
  async updateEquipmentLocation(id, body) {
    const r = await fetch(`${API_BASE}/equipment/${id}/location`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json', 'X-Staff-Key': STAFF_KEY },
      body: JSON.stringify(body),
    });
    return r.json();
  },
  async addEquipment(body) {
    const r = await fetch(`${API_BASE}/equipment`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'X-Staff-Key': STAFF_KEY },
      body: JSON.stringify(body),
    });
    return r.json();
  },

  // ── QR Codes ─────────────────────────────────────────────
  async getQR(stationId) {
    const r = await fetch(`${API_BASE}/qr/${stationId}`);
    return r.json();
  },
  async getAllQR() {
    const r = await fetch(`${API_BASE}/qr`);
    return r.json();
  },
};
