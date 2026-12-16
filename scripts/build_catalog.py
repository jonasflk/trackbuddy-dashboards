#!/usr/bin/env python3
"""Prüft alle Dashboards in dashboards/ und baut daraus catalog.json (lädt die App)."""
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def entry(path):
    preset = json.loads(path.read_text(encoding="utf-8"))
    description = preset.pop("description", None)
    if "layout" not in preset:
        raise ValueError("kein einzelnes Dashboard (im Dashboards-Tab über „Teilen“ exportieren)")
    layout = preset["layout"]
    rows, columns, used = layout["rows"], layout["columns"], set()
    if not (1 <= rows <= 20 and 1 <= columns <= 20 and layout["cells"]):
        raise ValueError("ungültiges Raster")
    for cell in layout["cells"]:
        for r in range(cell["row"], cell["row"] + cell.get("rowSpan", 1)):
            for c in range(cell["column"], cell["column"] + cell.get("columnSpan", 1)):
                if not (0 <= r < rows and 0 <= c < columns):
                    raise ValueError(f"Kachel außerhalb des Rasters (Zeile {r + 1}, Spalte {c + 1})")
                if (r, c) in used:
                    raise ValueError(f"Kacheln überlappen (Zeile {r + 1}, Spalte {c + 1})")
                used.add((r, c))
    result = {"id": preset["id"], "name": preset["name"], "preset": preset}
    if description:
        result["description"] = description
    content = json.dumps(result, sort_keys=True, ensure_ascii=False).encode()
    result["revision"] = hashlib.sha256(content).hexdigest()[:12]
    return result


def main():
    entries, errors, ids = [], [], {}
    for path in sorted((ROOT / "dashboards").glob("*.json")):
        try:
            item = entry(path)
            if item["id"] in ids:
                raise ValueError(f"gleiches Dashboard wie {ids[item['id']]} – alte Datei löschen")
            ids[item["id"]] = path.name
            entries.append(item)
        except (ValueError, KeyError, TypeError) as error:
            errors.append(f"{path.name}: {error!r}" if isinstance(error, KeyError) else f"{path.name}: {error}")
    if errors:
        sys.exit("Nicht veröffentlicht:\n" + "\n".join(errors))
    entries.sort(key=lambda e: e["preset"]["createdAt"], reverse=True)
    text = json.dumps({"dashboards": entries}, sort_keys=True, ensure_ascii=False, indent=1)
    (ROOT / "catalog.json").write_text(text + "\n", encoding="utf-8")
    print(f"{len(entries)} Dashboards im Katalog")


if __name__ == "__main__":
    main()
