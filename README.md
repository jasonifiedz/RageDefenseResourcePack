# RageDefenseResourcePack

Minecraft Java 1.21.8 · Overworld

Run `./create_resourcepack.sh` to package the checked-in assets and pack.mcmeta as RageDefenseResourcePack.zip. Only Python 3 is required. The build never publishes or installs the ZIP.

Edit `generate.py` and run `python3 generate.py` with Pillow installed to redraw the HUD, inventory and items. This overwrites generated files. Run the build again after changes.

Edit the 16×16 menu PNGs in `assets/ragedefense/textures/item/ui/<material>/<key>.png` directly. The build generates their item and model definitions. The perk guide and countdown share `assets/minecraft/textures/item/rd_clock.png`. The lobby and wave controls use `ui/clock/quick.png` and `ui/clock/wave.png`. After packaging, run `python3 check_icons.py` with Pillow to check the ZIP, material silhouettes and controls in grayscale.

The Start wave and Wave speed icons share the multiplier overlays in `assets/ragedefense/textures/item/wave_speed/`. Core sends the room's active speed in custom model data float 0. The pack uses the base icon at 1× or when the value is absent. Flag 0 adds the `wave_perk.png` sparkle when the player must pick a perk. The stakes button switches from `ui/bell/stakes.png` to `ui/bell/stakes_raised.png` in both the hotbar and perk menu.

Run Core's `node playtest/menu-art.cjs Player --speed` with a local operator who has `ragedefense.speed` to check speeds. Use `playtest/twists.cjs` with `--pack` on the disposable server described in that script to check stakes and perk transitions.

Enable one copy of the pack when playing RageDefense. It replaces common item models and menus for the duration of the session. Disable it before playing elsewhere.

The bow uses the Java use-duration model property. Rest, draw, partial tension and full tension are distinct models. The menu and quiver variants use custom model data string `chalkvale`. Check the pack in first person and in the inventory after regenerating.

Push the generated assets, pack.mcmeta or packaging script to main to publish a [new release](https://github.com/jasonifiedz/RageDefenseResourcePack/releases/latest). Editing generate.py alone does not redraw the checked-in art. The release job validates the ZIP and Core checks its GitHub SHA-256 digest before offering it to players.

The Overworld sword, both bow sets and iron golem artwork come from [RageMines-ResourcePack](https://github.com/jasonifiedz/RageMines-ResourcePack/tree/afb4623/assets/minecraft). Run `python3 hero_models.py` to rebuild the `rd_overworld` and `rd_cave` selectors without redrawing the fallback art.
