import json
import sqlite3
import urllib.error
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

DB_PATH = Path("apis.db")

HTML_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Freemium APIs Explorer</title>
<style>
  :root { --bg: #0f172a; --card: #1e293b; --border: #334155; --text: #f8fafc; --muted: #94a3b8; --accent: #38bdf8; }
  * { box-sizing: border-box; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
  body { margin: 0; background: var(--bg); color: var(--text); padding: 24px; }
  .header { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 16px; margin-bottom: 20px; }
  h1 { margin: 0; font-size: 1.5rem; }
  .badge { background: #0284c7; padding: 4px 10px; border-radius: 999px; font-size: 0.8rem; font-weight: 600; }
  .controls { display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 10px; margin-bottom: 20px; }
  input, select, button { background: var(--card); color: var(--text); border: 1px solid var(--border); padding: 10px 12px; border-radius: 8px; font-size: 0.88rem; }
  button { background: #0284c7; border: none; cursor: pointer; font-weight: 600; }
  button:hover { background: #0369a1; }
  .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(340px, 1fr)); gap: 14px; }
  .card { background: var(--card); border: 1px solid var(--border); border-radius: 10px; padding: 16px; display: flex; flex-direction: column; justify-content: space-between; gap: 12px; }
  .cat { font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.04em; color: var(--accent); font-weight: 700; line-height: 1.35; }
  .title { font-size: 1.05rem; font-weight: 700; margin: 6px 0; }
  .desc { font-size: 0.88rem; color: var(--muted); line-height: 1.4; }
  .tags { display: flex; gap: 6px; flex-wrap: wrap; font-size: 0.75rem; }
  .tag { background: #0f172a; border: 1px solid var(--border); padding: 3px 8px; border-radius: 6px; }
  .actions { display: flex; gap: 8px; }
  .actions a, .actions button { flex: 1; text-align: center; text-decoration: none; padding: 8px; border-radius: 6px; font-size: 0.82rem; }
  .actions a { background: #334155; color: var(--text); }
  .modal { display: none; position: fixed; inset: 0; background: rgba(0,0,0,0.75); align-items: center; justify-content: center; padding: 20px; }
  .modal.open { display: flex; }
  .modal-box { background: var(--card); border: 1px solid var(--border); border-radius: 12px; width: 100%; max-width: 720px; padding: 20px; }
  .modal-row { display: flex; gap: 8px; margin: 12px 0; }
  .modal-row input { flex: 1; }
  pre { background: #020617; padding: 14px; border-radius: 8px; max-height: 360px; overflow: auto; font-size: 0.82rem; color: #e2e8f0; white-space: pre-wrap; word-break: break-word; }
</style>
</head>
<body>
  <div class="header">
    <h1>Freemium APIs Explorer <span class="badge" id="countBadge">Loading...</span></h1>
  </div>

  <div class="controls">
    <input id="q" type="text" placeholder="Search APIs (e.g. diabetes, liver, surgery, LOINC)..." oninput="loadApis()" />
    <select id="category" onchange="onCategoryChange()"><option value="">All Categories</option></select>
    <select id="sub_category" onchange="onSubCategoryChange()"><option value="">All Sub-Categories</option></select>
    <select id="sub_sub_category" onchange="loadApis()"><option value="">All Sub-Sub-Categories</option></select>
    <select id="auth" onchange="loadApis()">
      <option value="">Any Auth</option>
      <option value="No">No Auth Required</option>
      <option value="apiKey">API Key</option>
      <option value="OAuth">OAuth</option>
    </select>
    <select id="cors" onchange="loadApis()">
      <option value="">Any CORS</option>
      <option value="Yes">CORS: Yes</option>
      <option value="No">CORS: No</option>
    </select>
    <select id="region" onchange="loadApis()">
      <option value="">All Regions (Global + India)</option>
      <option value="india">India Only (DPI & Indian APIs)</option>
    </select>
  </div>

  <div class="grid" id="grid"></div>

  <div class="modal" id="testerModal" onclick="if(event.target===this) closeModal()">
    <div class="modal-box">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <strong id="modalTitle">Test Endpoint</strong>
        <button onclick="closeModal()" style="background:#334155;">Close</button>
      </div>
      <div class="modal-row">
        <input id="testUrl" type="text" />
        <button onclick="sendTest()">Send GET</button>
      </div>
      <div id="statusLine" style="font-size:0.82rem;color:var(--accent);margin-bottom:8px;"></div>
      <pre id="responseBox">Click "Send GET" to inspect the live response...</pre>
    </div>
  </div>

<script>
async function init() {
  const res = await fetch('/api/taxonomy');
  const cats = await res.json();
  const sel = document.getElementById('category');
  cats.forEach(c => {
    const opt = document.createElement('option');
    opt.value = c; opt.textContent = c;
    sel.appendChild(opt);
  });
  loadApis();
}

async function onCategoryChange() {
  const cat = document.getElementById('category').value;
  const subSel = document.getElementById('sub_category');
  const subSubSel = document.getElementById('sub_sub_category');
  subSel.innerHTML = '<option value="">All Sub-Categories</option>';
  subSubSel.innerHTML = '<option value="">All Sub-Sub-Categories</option>';
  if (cat) {
    const res = await fetch('/api/taxonomy?category=' + encodeURIComponent(cat));
    const subs = await res.json();
    subs.forEach(s => {
      const opt = document.createElement('option');
      opt.value = s; opt.textContent = s;
      subSel.appendChild(opt);
    });
  }
  loadApis();
}

async function onSubCategoryChange() {
  const cat = document.getElementById('category').value;
  const sub = document.getElementById('sub_category').value;
  const subSubSel = document.getElementById('sub_sub_category');
  subSubSel.innerHTML = '<option value="">All Sub-Sub-Categories</option>';
  if (cat && sub) {
    const res = await fetch('/api/taxonomy?category=' + encodeURIComponent(cat) + '&sub_category=' + encodeURIComponent(sub));
    const subSubs = await res.json();
    subSubs.forEach(ss => {
      const opt = document.createElement('option');
      opt.value = ss; opt.textContent = ss;
      subSubSel.appendChild(opt);
    });
  }
  loadApis();
}

async function loadApis() {
  const params = new URLSearchParams({
    q: document.getElementById('q').value,
    category: document.getElementById('category').value,
    sub_category: document.getElementById('sub_category').value,
    sub_sub_category: document.getElementById('sub_sub_category').value,
    auth: document.getElementById('auth').value,
    cors: document.getElementById('cors').value,
    region: document.getElementById('region').value,
  });
  const res = await fetch('/api/list?' + params.toString());
  const data = await res.json();
  document.getElementById('countBadge').textContent = `${data.total} matches (showing ${data.items.length})`;
  const grid = document.getElementById('grid');
  grid.innerHTML = data.items.map(item => `
    <div class="card">
      <div>
        <div class="cat">${item.category} › ${item.sub_category} › ${item.sub_sub_category}</div>
        <div class="title">${item.name}</div>
        <div class="desc">${item.description}</div>
      </div>
      <div>
        <div class="tags" style="margin-bottom:10px;">
          <span class="tag">Auth: <strong>${item.auth || 'No'}</strong></span>
          <span class="tag">HTTPS: <strong>${item.https}</strong></span>
          <span class="tag">CORS: <strong>${item.cors}</strong></span>
        </div>
        <div class="actions">
          <a href="${item.url}" target="_blank" rel="noopener">Docs / Site</a>
          <button onclick="openModal('${item.name.replace(/'/g, "\\'")}', '${item.url.replace(/'/g, "\\'")}')">Test URL</button>
        </div>
      </div>
    </div>
  `).join('');
}

function openModal(name, url) {
  document.getElementById('modalTitle').textContent = 'Test: ' + name;
  document.getElementById('testUrl').value = url;
  document.getElementById('statusLine').textContent = '';
  document.getElementById('responseBox').textContent = 'Click "Send GET" to inspect the live response...';
  document.getElementById('testerModal').classList.add('open');
}
function closeModal() { document.getElementById('testerModal').classList.remove('open'); }

async function sendTest() {
  const url = document.getElementById('testUrl').value;
  document.getElementById('statusLine').textContent = 'Requesting...';
  const res = await fetch('/api/proxy?url=' + encodeURIComponent(url));
  const data = await res.json();
  document.getElementById('statusLine').textContent = `Status: ${data.status} | Content-Type: ${data.content_type}`;
  document.getElementById('responseBox').textContent = data.body;
}

init();
</script>
</body>
</html>
"""

class Handler(BaseHTTPRequestHandler):
    def send_json(self, payload, status=200):
        raw = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query)

        if parsed.path == "/":
            raw = HTML_PAGE.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
            return

        if parsed.path == "/api/taxonomy":
            cat = qs.get("category", [""])[0].strip()
            sub = qs.get("sub_category", [""])[0].strip()
            conn = sqlite3.connect(DB_PATH)
            if cat and sub:
                rows = [r[0] for r in conn.execute("SELECT DISTINCT sub_sub_category FROM apis WHERE category=? AND sub_category=? ORDER BY sub_sub_category", (cat, sub)).fetchall()]
            elif cat:
                rows = [r[0] for r in conn.execute("SELECT DISTINCT sub_category FROM apis WHERE category=? ORDER BY sub_category", (cat,)).fetchall()]
            else:
                rows = [r[0] for r in conn.execute("SELECT DISTINCT category FROM apis ORDER BY category").fetchall()]
            conn.close()
            self.send_json(rows)
            return

        if parsed.path == "/api/list":
            q = qs.get("q", [""])[0].strip()
            cat = qs.get("category", [""])[0].strip()
            sub = qs.get("sub_category", [""])[0].strip()
            sub_sub = qs.get("sub_sub_category", [""])[0].strip()
            auth = qs.get("auth", [""])[0].strip()
            cors = qs.get("cors", [""])[0].strip()
            region = qs.get("region", [""])[0].strip()

            where, params = [], []
            if q:
                where.append("(name LIKE ? OR description LIKE ? OR sub_category LIKE ? OR sub_sub_category LIKE ?)")
                params.extend([f"%{q}%", f"%{q}%", f"%{q}%", f"%{q}%"])
            if cat:
                where.append("category = ?")
                params.append(cat)
            if sub:
                where.append("sub_category = ?")
                params.append(sub)
            if sub_sub:
                where.append("sub_sub_category = ?")
                params.append(sub_sub)
            if auth:
                where.append("auth = ?")
                params.append(auth)
            if cors:
                where.append("cors = ?")
                params.append(cors)
            if region == "india":
                india_terms = [
                    "India", "Indian", "Indic", ".gov.in", ".nic.in", ".org.in", ".res.in",
                    "VAHAN", "Sarathi", "BHASHINI", "ABDM", "IMD", "FSSAI", "ONDC",
                    "UPI", "RBI", "NSE", "BSE", "GST", "ISRO", "ULIP", "IRCTC",
                    "EPFO", "NPCI", "AMFI", "MoSPI", "CDSCO", "eCourts", "Krutrim",
                    "Sarvam", "AI4Bharat", "Mappls", "Agmarknet", "Jan Aushadhi", "PM-JAY", "AYUSH"
                ]
                conds = []
                for t in india_terms:
                    conds.append("name LIKE ? OR description LIKE ? OR url LIKE ?")
                    params.extend([f"%{t}%", f"%{t}%", f"%{t}%"])
                # Exclude false-positive substring 'indicators' when 'India' isn't actually present
                where.append(f"({' OR '.join(conds)}) AND NOT (LOWER(name || ' ' || description || ' ' || url) NOT LIKE '%india%' AND LOWER(name || ' ' || description || ' ' || url) NOT LIKE '%indic%' AND LOWER(url) NOT LIKE '%.in/%' AND LOWER(description) LIKE '%indicators%')")

            clause = ("WHERE " + " AND ".join(where)) if where else ""
            conn = sqlite3.connect(DB_PATH)
            conn.row_factory = sqlite3.Row
            total = conn.execute(f"SELECT COUNT(*) FROM apis {clause}", params).fetchone()[0]
            rows = conn.execute(f"SELECT * FROM apis {clause} ORDER BY id DESC LIMIT 500", params).fetchall()
            conn.close()
            self.send_json({"total": total, "items": [dict(r) for r in rows]})
            return

        if parsed.path == "/api/proxy":
            target = qs.get("url", [""])[0].strip()
            try:
                req = urllib.request.Request(target, headers={"User-Agent": "FreemiumAPIs-Explorer/1.0"})
                with urllib.request.urlopen(req, timeout=10) as resp:
                    ctype = resp.headers.get("Content-Type", "")
                    body = resp.read(20000).decode("utf-8", errors="replace")
                    if "json" in ctype:
                        try:
                            body = json.dumps(json.loads(body), indent=2)
                        except Exception:
                            pass
                    self.send_json({"status": resp.status, "content_type": ctype, "body": body})
            except urllib.error.HTTPError as e:
                self.send_json({"status": e.code, "content_type": "error", "body": e.read(5000).decode("utf-8", errors="replace")})
            except Exception as e:
                self.send_json({"status": "ERROR", "content_type": "error", "body": str(e)})
            return

        self.send_response(404)
        self.end_headers()

if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8080), Handler)
    print("API Explorer running at http://127.0.0.1:8080 (Press Ctrl+C to stop)")
    server.serve_forever()
