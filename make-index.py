#!/usr/bin/env python3
"""Makes index.json, the list the game reads, from the files in modules/. Run it after adding or changing one."""
import json
import pathlib
import re
import sys

here = pathlib.Path(__file__).parent
found, wrong = [], []
for f in sorted((here / "modules").glob("*.json")):
    try:
        m = json.loads(f.read_text(encoding="utf-8"))
    except ValueError as e:
        wrong.append(f"{f.name}: {e}")
        continue
    ident = m.get("id", "")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,39}", ident):
        wrong.append(f'{f.name}: "id" must be small letters, digits and dashes')
    elif f.name != ident + ".json":
        wrong.append(f"{f.name}: name the file {ident}.json, as its id")
    elif not m.get("name") or not m.get("version"):
        wrong.append(f'{f.name}: it needs a "name" and a "version"')
    else:
        found.append({k: m[k] for k in ("id", "name", "version", "author", "description", "servers") if m.get(k)} | {"file": f"modules/{f.name}"})
if wrong:
    sys.exit("Nothing written:\n  " + "\n  ".join(wrong))
(here / "index.json").write_text(json.dumps({"format": 1, "modules": found}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"index.json: {len(found)} modules")
