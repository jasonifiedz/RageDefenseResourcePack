#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
python3 - <<'PY'
import zipfile, pathlib, json
from pathlib import Path
out=Path("RageDefenseResourcePack.zip")
with zipfile.ZipFile(out.with_suffix(".tmp"),"w") as z:
 for f in [Path("pack.mcmeta"),*sorted(Path("assets").rglob("*"))]:
  if not f.is_file() or f.suffix not in {".png",".json",".mcmeta",".ogg"}:continue
  if f.suffix in {".json",".mcmeta"}:json.loads(f.read_bytes())
  z.writestr(zipfile.ZipInfo(f.as_posix()),f.read_bytes(),zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(out.with_suffix(".tmp")) as z:
 if z.testzip() or json.loads(z.read("pack.mcmeta"))["pack"]["pack_format"] != 64:
  raise ValueError("Expected a valid Java 1.21.8 ZIP")
 if not any(n.startswith("assets/minecraft/") and n.endswith(".png") for n in z.namelist()):
  raise ValueError("Missing textures")
 if out.with_suffix(".tmp").stat().st_size > 8*1024*1024 or sum(i.file_size for i in z.infolist()) > 32*1024*1024:
  raise ValueError("Pack exceeds Core download or unpack limit")
out.with_suffix(".tmp").replace(out)
print(out.resolve())
PY
