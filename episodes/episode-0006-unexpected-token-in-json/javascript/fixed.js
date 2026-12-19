// The fix: check the status and the content type before parsing.
const start = require("./_server");

async function getJSON(url) {
  const res = await fetch(url);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  const type = res.headers.get("content-type") || "";
  if (!type.includes("application/json")) throw new Error("Response is not JSON");
  return res.json();
}

start().then(async (server) => {
  const base = `http://localhost:${server.address().port}`;
  try {
    console.log(JSON.stringify(await getJSON(`${base}/api/users`)));
    await getJSON(`${base}/broken`);
  } catch (err) {
    console.log("API Error:", err.message);
  } finally {
    server.close();
  }
});
