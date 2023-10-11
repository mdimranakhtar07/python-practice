import json
from pathlib import Path

data = {"users": [{"id": 1, "name": "ada"}, {"id": 2, "name": "alan"}]}
p = Path("data.json")
p.write_text(json.dumps(data, indent=2))

loaded = json.loads(p.read_text())
print(loaded["users"][0]["name"])
p.unlink()
