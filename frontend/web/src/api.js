const API_BASE = import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

async function request(path, options = {}) {
  const response = await fetch(`${API_BASE}${path}`, options);
  const payload = await response.json().catch(() => ({}));
  if (!response.ok) {
    const message = payload.detail || `Request failed (${response.status})`;
    throw new Error(message);
  }
  return payload;
}

export const api = {
  health: () => request("/health"),
  summary: () => request("/dashboard/summary"),
  findings: (params = {}) => {
    const query = new URLSearchParams();
    Object.entries(params).forEach(([key, value]) => {
      if (value !== undefined && value !== null && value !== "") query.set(key, value);
    });
    return request(`/findings?${query.toString()}`);
  },
  customers: (search = "") => request(`/customers?search=${encodeURIComponent(search)}`),
  orders: () => request("/operations/orders"),
  payments: () => request("/operations/payments"),
  analyzeSample: () => request("/analyze/sample", { method: "POST" }),
  upload: (file) => {
    const body = new FormData();
    body.append("file", file);
    return request("/analyze/upload", { method: "POST", body });
  },
  updateFinding: (id, status) => request(`/findings/${id}/status`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ status }),
  }),
};
