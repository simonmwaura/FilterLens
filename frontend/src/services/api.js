const BASE = "http://localhost:8000/api";

export async function classifyText(text) {
  const res = await fetch(`${BASE}/classify`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text }),
  });
  if (!res.ok) throw new Error("Request failed");
  return res.json();
}
