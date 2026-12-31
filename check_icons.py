"""Check the hand-drawn GUI sprites against the Java pack just built."""
import json
from pathlib import Path
from zipfile import ZipFile

from PIL import Image


ROOT = Path(__file__).resolve().parent
UI = ROOT / "assets/ragedefense/textures/item/ui"


def check_speed_models(pack, model, ref, perk=False):
    if (model["type"], model["property"], model["index"]) != ("minecraft:range_dispatch", "minecraft:custom_model_data", 0):
        raise ValueError(f"Wrong wave speed selector for {ref}")
    if [entry["threshold"] for entry in model["entries"]] != [2, 3, 5]:
        raise ValueError(f"Unexpected wave speeds for {ref}")
    for entry in [{"threshold": 1, "model": model["fallback"]}, *model["entries"]]:
        rate = entry["threshold"]
        variant = entry["model"]["model"].removeprefix("ragedefense:")
        layers = json.loads(pack.read(f"assets/ragedefense/models/{variant}.json"))
        expected = [ref]
        if perk:
            expected.append("ragedefense:item/wave_perk")
        if rate > 1:
            expected.append(f"ragedefense:item/wave_speed/{rate}")
        if layers["textures"] != {f"layer{i}": name for i, name in enumerate(expected)}:
            raise ValueError(f"Wrong {rate}× badge for {ref}")
    return model["fallback"]


def check_icons(pack):
    materials = {}
    icons = {}
    badges = [UI.parent / "wave_perk.png", *sorted((UI.parent / "wave_speed").glob("*.png"))]
    for path in [*sorted(UI.glob("*/*.png")), *badges, ROOT / "assets/minecraft/textures/item/rd_clock.png"]:
        name = path.relative_to(ROOT).as_posix()
        if path.read_bytes() != pack.read(name):
            raise ValueError(f"Rebuild the ZIP after changing {name}")
        with Image.open(path) as image:
            rgba = image.convert("RGBA")
        alpha = rgba.getchannel("A")
        if rgba.size != (16, 16) or any(alpha.histogram()[1:255]) or alpha.getextrema() != (0, 255):
            raise ValueError(f"Expected 16x16 pixel art with a transparent background: {name}")
        if path.stem.startswith("part_"):
            shape = alpha.tobytes()
            if shape in materials:
                raise ValueError(f"Same material silhouette: {path.stem} and {materials[shape]}")
            materials[shape] = path.stem

        key = f"{path.parent.name}/{path.stem}"
        if path.is_relative_to(UI):
            model = f"ui/{key}"
            item = json.loads(pack.read(f"assets/ragedefense/items/{model}.json"))
            layers = json.loads(pack.read(f"assets/ragedefense/models/item/{model}.json"))
            ref = f"ragedefense:item/{model}"
            base = item["model"]
            if key == "clock/wave":
                if (base["type"], base["property"], base["index"]) != ("minecraft:condition", "minecraft:custom_model_data", 0):
                    raise ValueError("Wrong perk selector")
                check_speed_models(pack, base["on_true"], ref, perk=True)
                base = base["on_false"]
            if key in ("clock/wave", "feather/speed"):
                base = check_speed_models(pack, base, ref)
            if base["model"] != ref or layers["textures"]["layer0"] != ref:
                raise ValueError(f"Broken icon mapping: {key}")
        # Compare visible detail without relying on hue or hidden RGB values.
        gray = Image.new("L", rgba.size, 167)
        gray.paste(rgba.convert("L"), mask=alpha)
        icons[key] = gray.tobytes()

    groups = [
        ("wave_speed/2", "wave_speed/3", "wave_speed/5"),
        ("gray_dye/affordable", "lime_dye/affordable"),
        ("bell/warning", "bell/stakes", "bell/stakes_raised"),
        ("clock/quick", "clock/wave", "item/rd_clock"),
        ("leather_helmet/solo", "iron_helmet/duo"),
        ("feather/speed", "tipped_arrow/perk_pierce"),
        ("sunflower/redraw", "recovery_compass/endless", "crafting_table/trade"),
    ]
    for key in icons:
        if "/tower_" in key and key.endswith("_left"):
            groups.append(tuple(key.removesuffix("left") + path for path in ("left", "right", "third", "ultimate")))
    for group in groups:
        if len({icons[key] for key in group}) != len(group):
            raise ValueError(f"Identical controls in grayscale: {group}")
    print(f"Checked {len(icons)} sprites and {len(materials)} material silhouettes")


if __name__ == "__main__":
    with ZipFile(ROOT / "RageDefenseResourcePack.zip") as pack:
        check_icons(pack)
