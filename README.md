# RageDefenseResourcePack

Minecraft Java 1.21.8 · Overworld

Run `./create_resourcepack.sh` to package the checked-in assets and pack.mcmeta as RageDefenseResourcePack.zip. Only Python 3 is required. The build never publishes or installs the ZIP.

Edit `generate.py` and run `python3 generate.py` with Pillow installed to redraw the HUD, inventory and items. This overwrites generated files. Run the build again after changes.

Enable one copy of the pack when playing RageDefense. It replaces common item models and menus for the duration of the session. Disable it before playing elsewhere.

The bow uses the Java use-duration model property. Rest, draw, partial tension and full tension are distinct models. The menu and quiver variants use custom model data string `chalkvale`. Check the pack in first person and in the inventory after regenerating.
