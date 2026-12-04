import json
import re
import sqlite3
from pathlib import Path

README_PATH = Path("README.md")
JSON_OUT = Path("apis.json")
DB_OUT = Path("apis.db")

def parse_readme(md_text: str) -> list[dict]:
    apis = []
    current_category = "Uncategorized"
    row_pattern = re.compile(
        r"^\|\s*\[(?P<name>[^\]]+)\]\((?P<url>[^)]+)\)\s*\|\s*(?P<desc>[^|]+?)\s*\|\s*(?P<auth>[^|]+?)\s*\|\s*(?P<https>[^|]+?)\s*\|\s*(?P<cors>[^|]+?)\s*\|$"
    )

    for line in md_text.splitlines():
        line = line.strip()
        if line.startswith("### "):
            current_category = line.replace("### ", "").strip()
            continue

        match = row_pattern.match(line)
        if match:
            apis.append({
                "category": current_category,
                "name": match.group("name").strip(),
                "url": match.group("url").strip(),
                "description": match.group("desc").strip(),
                "auth": match.group("auth").strip().strip("`"),
                "https": match.group("https").strip(),
                "cors": match.group("cors").strip(),
            })
    return apis

def save_outputs(apis: list[dict]) -> None:
    JSON_OUT.write_text(json.dumps(apis, indent=2, ensure_ascii=False), encoding="utf-8")

    conn = sqlite3.connect(DB_OUT)
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS apis (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT,
            name TEXT,
            url TEXT,
            description TEXT,
            auth TEXT,
            https TEXT,
            cors TEXT
        )
    """)
    conn.execute("DELETE FROM apis;")
    conn.executemany(
        "INSERT INTO apis (category, name, url, description, auth, https, cors) VALUES (:category, :name, :url, :description, :auth, :https, :cors)",
        apis,
    )
    conn.commit()
    conn.close()

if __name__ == "__main__":
    entries = parse_readme(README_PATH.read_text(encoding="utf-8"))
    save_outputs(entries)
    print(f"Parsed {len(entries)} APIs into {JSON_OUT} and {DB_OUT}")
