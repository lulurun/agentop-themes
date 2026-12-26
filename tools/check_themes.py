"""Check catalog coverage and file layout. Test rendering in agentop separately."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
catalog = (root / "README.md").read_text()
seen = set()
for path in sorted((root / "themes").glob("*/*.json")):
    theme = json.loads(path.read_text())
    if theme.get("format") != "agentop-theme" or not all(
        theme.get(key) for key in ("name", "schema", "light", "dark")
    ):
        raise SystemExit(f"Incomplete theme: {path}")
    if theme.get("id") != path.stem or path.stem in seen:
        raise SystemExit(f"Duplicate ID or filename mismatch: {path}")
    seen.add(path.stem)
    url = f"https://raw.githubusercontent.com/lulurun/agentop-themes/main/{path.relative_to(root)}"
    if f"]({url})" not in catalog or not (path.parent / "README.md").is_file():
        raise SystemExit(f"Missing catalog link or family README: {path}")

for name in ("aurora-inspired.json", "aurora-inspired-effects.json"):
    if (root / name).read_bytes() != (root / "themes/aurora" / name).read_bytes():
        raise SystemExit(f"Refresh the legacy download: {name}")
print(f"Checked {len(seen)} themes")
