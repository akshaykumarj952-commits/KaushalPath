async function request(path, options) {
  let response;
  try {
    response = await fetch(path, options);
  } catch {
    throw new Error("Can't reach the server. Is the backend running on port 8000?");
  }
  const body = await response.json().catch(() => null);
  if (!response.ok) {
    if (typeof body?.detail === "string") throw new Error(body.detail);
    if (response.status === 422) throw new Error("Some input is too long or not valid. Shorten it and try again.");
    throw new Error("Can't complete the request. Is the backend running on port 8000?");
  }
  if (!body) throw new Error("The server sent an empty reply. Try again.");
  return body;
}

export const getRoles = () => request("/api/roles");

export const analyze = (payload, signal) =>
  request("/api/analyze", {
    method: "POST",
    signal,
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
