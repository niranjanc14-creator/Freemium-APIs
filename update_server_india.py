from pathlib import Path

p = Path("server.py")
code = p.read_text(encoding="utf-8")

# 1. Add India filter dropdown in HTML controls
old_select = """    <select id="cors" onchange="loadApis()">
      <option value="">Any CORS</option>
      <option value="Yes">CORS: Yes</option>
      <option value="No">CORS: No</option>
    </select>"""

new_select = """    <select id="cors" onchange="loadApis()">
      <option value="">Any CORS</option>
      <option value="Yes">CORS: Yes</option>
      <option value="No">CORS: No</option>
    </select>
    <select id="region" onchange="loadApis()">
      <option value="">All Regions (Global + India)</option>
      <option value="india">India Only (DPI & Indian APIs)</option>
    </select>"""

# 2. Pass region param in JS loadApis()
old_js = """    auth: document.getElementById('auth').value,
    cors: document.getElementById('cors').value,"""

new_js = """    auth: document.getElementById('auth').value,
    cors: document.getElementById('cors').value,
    region: document.getElementById('region').value,"""

# 3. Filter in Python /api/list handler
old_py = """            auth = qs.get("auth", [""])[0].strip()
            cors = qs.get("cors", [""])[0].strip()"""

new_py = """            auth = qs.get("auth", [""])[0].strip()
            cors = qs.get("cors", [""])[0].strip()
            region = qs.get("region", [""])[0].strip()"""

old_where = """            if cors:
                where.append("cors = ?")
                params.append(cors)"""

new_where = """            if cors:
                where.append("cors = ?")
                params.append(cors)
            if region == "india":
                where.append("(name LIKE '%India%' OR description LIKE '%India%' OR name LIKE '%VAHAN%' OR name LIKE '%Sarathi%' OR name LIKE '%BHASHINI%' OR name LIKE '%ABDM%' OR name LIKE '%IMD%' OR name LIKE '%FSSAI%' OR name LIKE '%ONDC%' OR name LIKE '%UPI%' OR name LIKE '%RBI%' OR name LIKE '%NSE%' OR name LIKE '%BSE%' OR name LIKE '%GST%' OR name LIKE '%ISRO%' OR name LIKE '%ULIP%')")"""

assert old_select in code and old_js in code and old_py in code and old_where in code, "Pattern mismatch"
code = code.replace(old_select, new_select).replace(old_js, new_js).replace(old_py, new_py).replace(old_where, new_where)
p.write_text(code, encoding="utf-8")
print("server.py upgraded with India Region filter!")
