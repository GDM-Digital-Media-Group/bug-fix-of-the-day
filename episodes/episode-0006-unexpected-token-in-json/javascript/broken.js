// Reproduces the bug: parses an HTML error page as JSON.
const start = require("./_server");
start().then(async (server) => {
  const base = `http://localhost:${server.address().port}`;
  try {
    const res = await fetch(`${base}/broken`);
    console.log(await res.json());
  } finally {
    server.close();
  }
});
