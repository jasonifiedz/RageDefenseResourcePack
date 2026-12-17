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
out.with_suffix(".tmp").replace(out)
print(out.resolve())
PY
