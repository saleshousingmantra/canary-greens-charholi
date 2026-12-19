// Static server that gzips text like a real host. Use it for Lighthouse and audit.js: python's http.server sends
// uncompressed files and understates speed (Ceratec home: Lighthouse 87 uncompressed, 99 compressed).
// Usage: node serve_gzip.js <site-folder> [port]      (default port 8091)
const http = require('http'), fs = require('fs'), path = require('path'), zlib = require('zlib');
const root = path.resolve(process.argv[2] || '.'), port = +(process.argv[3] || 8091);
const mime = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'application/javascript', '.webp': 'image/webp', '.woff2': 'font/woff2', '.png': 'image/png', '.jpg': 'image/jpeg', '.ico': 'image/x-icon', '.svg': 'image/svg+xml', '.json': 'application/json', '.webmanifest': 'application/manifest+json', '.xml': 'application/xml', '.txt': 'text/plain' };
http.createServer((q, s) => {
  let f = path.join(root, decodeURIComponent(q.url.split('?')[0]));
  if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
  if (!fs.existsSync(f)) { s.writeHead(404, { 'Content-Type': 'text/html' }); const nf = path.join(root, '404.html'); return s.end(fs.existsSync(nf) ? fs.readFileSync(nf) : 'Not found'); }
  const ext = path.extname(f), h = { 'Content-Type': mime[ext] || 'application/octet-stream', 'Cache-Control': ext === '.html' ? 'no-cache' : 'public, max-age=31536000, immutable' };
  let b = fs.readFileSync(f);
  if (['.html', '.css', '.js', '.xml', '.webmanifest', '.txt'].includes(ext) && /gzip/.test(q.headers['accept-encoding'] || '')) { b = zlib.gzipSync(b); h['Content-Encoding'] = 'gzip'; }
  s.writeHead(200, h); s.end(b);
}).listen(port, () => console.log('serving ' + root + ' (gzip) on http://localhost:' + port));
