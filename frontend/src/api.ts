const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

export const api = {
  get: (e: string) => fetch(`${API_URL}${e}`).then((r) => r.json()),
  post: (e: string, d: unknown) =>
    fetch(`${API_URL}${e}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(d),
    }).then((r) => r.json()),
};
