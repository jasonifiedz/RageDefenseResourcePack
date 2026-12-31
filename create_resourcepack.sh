#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
python3 - <<'PY'
import zipfile, pathlib, json
from pathlib import Path
out=Path("RageDefenseResourcePack.zip")
def wave_models(z,key,perk=False):
 # Float 0 is the approved wave speed. The clock also reads flag 0 for a pending perk.
 def variant(speed):
  path=key+("_perk" if perk else "")+(f"_{speed}x" if speed>1 else "")
  layers=[key]
  if perk:layers.append("wave_perk")
  if speed>1:layers.append(f"wave_speed/{speed}")
  for layer in layers:
   if not Path(f"assets/ragedefense/textures/item/{layer}.png").is_file():
    raise ValueError(f"Missing {layer}")
  if path!=key:
   model={"parent":"minecraft:item/generated","textures":{f"layer{i}":f"ragedefense:item/{layer}" for i,layer in enumerate(layers)}}
   z.writestr(zipfile.ZipInfo(f"assets/ragedefense/models/item/{path}.json"),json.dumps(model),zipfile.ZIP_DEFLATED)
  return {"type":"minecraft:model","model":f"ragedefense:item/{path}"}
 return {"type":"minecraft:range_dispatch","property":"minecraft:custom_model_data","index":0,
         "fallback":variant(1),"entries":[{"threshold":speed,"model":variant(speed)} for speed in (2,3,5)]}

with zipfile.ZipFile(out.with_suffix(".tmp"),"w") as z:
 for f in [Path("pack.mcmeta"),*sorted(Path("assets").rglob("*"))]:
  if not f.is_file() or f.suffix not in {".png",".json",".mcmeta",".ogg"}:continue
  if f.suffix in {".json",".mcmeta"}:json.loads(f.read_bytes())
  z.writestr(zipfile.ZipInfo(f.as_posix()),f.read_bytes(),zipfile.ZIP_DEFLATED)
  # Compile named GUI sprites without changing the native material or its fallback model.
  ui=Path("assets/ragedefense/textures/item/ui")
  if f.is_relative_to(ui) and f.suffix==".png":
   material,filename=f.relative_to(ui).parts
   key=f"ui/{material}/{f.stem}"
   ref="ragedefense:item/"+key
   model={"parent":"minecraft:item/generated","textures":{"layer0":ref}}
   item={"model":{"type":"minecraft:model","model":ref}}
   if key=="ui/feather/speed":
    item["model"]=wave_models(z,key)
   elif key=="ui/clock/wave":
    item["model"]={"type":"minecraft:condition","property":"minecraft:custom_model_data","index":0,
                   "on_true":wave_models(z,key,True),"on_false":wave_models(z,key)}
   for name,definition in [(f"models/item/{key}",model),(f"items/{key}",item)]:
    z.writestr(zipfile.ZipInfo(f"assets/ragedefense/{name}.json"),json.dumps(definition),zipfile.ZIP_DEFLATED)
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
