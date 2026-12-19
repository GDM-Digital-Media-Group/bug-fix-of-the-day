// A tiny local API that misbehaves on purpose: /broken answers with an HTML error page.
const http = require("http");
module.exports = function start() {
  const server = http.createServer((req, res) => {
    if (req.url === "/api/users") {
      res.writeHead(200, { "Content-Type": "application/json" });
      res.end(JSON.stringify({ users: [{ id: 1, name: "Alice" }] }));
    } else {
      res.writeHead(500, { "Content-Type": "text/html" });
      res.end("<!DOCTYPE html><html><body><h1>Internal Server Error</h1></body></html>");
    }
  });
  return new Promise((ok) => server.listen(0, () => ok(server)));
};
