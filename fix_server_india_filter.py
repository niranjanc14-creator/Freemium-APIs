from pathlib import Path

p = Path("server.py")
code = p.read_text(encoding="utf-8")

# Replace the previous region block cleanly
import re
new_filter = '''            if region == "india":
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
                where.append(f"({' OR '.join(conds)}) AND NOT (LOWER(name || ' ' || description || ' ' || url) NOT LIKE '%india%' AND LOWER(name || ' ' || description || ' ' || url) NOT LIKE '%indic%' AND LOWER(url) NOT LIKE '%.in/%' AND LOWER(description) LIKE '%indicators%')")'''

code = re.sub(
    r'            if region == "india":\n                where\.append\([^\n]+\)',
    new_filter,
    code
)
p.write_text(code, encoding="utf-8")
print("Fixed India Only filter in server.py!")
