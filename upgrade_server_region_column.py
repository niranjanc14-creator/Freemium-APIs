import re
from pathlib import Path

p = Path("server.py")
code = p.read_text(encoding="utf-8")

# 1. Replace query filter to use exact region = 'India' column
code = re.sub(
    r'            if region == "india":[\s\S]*?(?=\n            clause =)',
    '            if region == "india":\n                where.append("region = ?")\n                params.append("India")\n',
    code
)

# 2. Show Region tag on each card in HTML
old_tag = """<span class="tag">CORS: <strong>${item.cors}</strong></span>"""
new_tag = """<span class="tag">CORS: <strong>${item.cors}</strong></span>
          <span class="tag">Region: <strong>${item.region || 'Global'}</strong></span>"""

assert old_tag in code, "Tag pattern not found"
code = code.replace(old_tag, new_tag)
p.write_text(code, encoding="utf-8")
print("server.py upgraded to use exact region='India' column & badge!")
