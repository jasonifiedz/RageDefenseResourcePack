"""Check the hand-drawn GUI sprites against the Java pack just built."""
import json
from pathlib import Path
from zipfile import ZipFile

from PIL import Image


ROOT = Path(__file__).resolve().parent
UI = ROOT / "assets/ragedefense/textures/item/ui"


def check_icons(pack):
    materials = {}
    icons = {}
    for path in [*sorted(UI.glob("*/*.png")), ROOT / "assets/minecraft/textures/item/rd_clock.png"]:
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
            if item["model"]["model"] != ref or layers["textures"]["layer0"] != ref:
                raise ValueError(f"Broken icon mapping: {key}")
        # Compare visible detail without relying on hue or hidden RGB values.
        gray = Image.new("L", rgba.size, 167)
        gray.paste(rgba.convert("L"), mask=alpha)
        icons[key] = gray.tobytes()

    groups = [
        ("gray_dye/affordable", "lime_dye/affordable"),
        ("bell/warning", "bell/stakes"),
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
