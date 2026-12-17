# RageDefenseResourcePack

Minecraft Java 1.21.8 · Overworld

Run `./create_resourcepack.sh` to package the checked-in assets and pack.mcmeta as RageDefenseResourcePack.zip. Only Python 3 is required. The build never publishes or installs the ZIP.

Edit `generate.py` and run `python3 generate.py` with Pillow installed to redraw the HUD, inventory and items. This overwrites generated files. Run the build again after changes.

Enable one copy of the pack when playing RageDefense. It replaces common item models and menus for the duration of the session. Disable it before playing elsewhere.

The bow uses the Java use-duration model property. Rest, draw, partial tension and full tension are distinct models. The menu and quiver variants use custom model data string `chalkvale`. Check the pack in first person and in the inventory after regenerating.

Push the generated assets, pack.mcmeta or packaging script to main to publish a [new release](https://github.com/jasonifiedz/RageDefenseResourcePack/releases/latest). Editing generate.py alone does not redraw the checked-in art. The release job validates the ZIP and Core checks its GitHub SHA-256 digest before offering it to players.
