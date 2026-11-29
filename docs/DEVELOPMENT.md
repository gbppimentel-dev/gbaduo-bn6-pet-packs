# Development

## Edit And Package Without A ROM

Python 3.9+ is sufficient. No emulator, proprietary data or Python package installation is required for this path.

```sh
python3 tools/validate.py
python3 tools/package.py
```

The editable pack trees are in `packs/bn6-gregar-pet/` and `packs/bn6-falzar-pet/`. ZIPs and checksums are written to `dist/`, with `manifest.json` at each archive root. A fixed ZIP timestamp and sorted paths make packaging repeatable within a Python/zlib toolchain. Local repack ZIP hashes may differ from the original Thor-tested release archives because the original build used different ZIP metadata. Their runtime file contents match; the release includes the exact originally installed ZIPs.

Validation checks manifest matching, format, entry points, 22 unique pages, navigation destinations, Lua module dependencies, read-only declarations, required font licensing, PNG signatures and prohibited file types. CI performs these structural checks and packaging. It does **not** run the emulator or claim to verify RAM-dependent behavior.

## Optional Full Generation With Your Own ROMs

The `scripts/` sources generate addresses, layouts, schemas, styles and small art resources. Generated `packs/` are checked in so normal contributors do not need ROMs or reference checkouts.

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python3 tools/fetch_references.py
mkdir -p roms validation
# Place your own matching USA rev0 ROMs in roms/.
# Their filenames must contain Gregar or Falzar respectively.
python3 scripts/build.py
python3 tools/validate.py
python3 tools/package.py
```

`fetch_references.py` clones pinned public bn6f, TextPet and companion-example references; it does not download game ROMs. Review their licenses and notices. CRC assertions reject different ROMs. Full generation overwrites generated pack files; keep edits in the source generators if you use this path. `validation/` receives local address reports, and remains ignored.

- `build_full.py`: exact matching and assembly of pack files.
- `romdata.py`, `shopdata.py`, `gameart.py`: binary format/address and artwork derivation.
- `layout_full.py`, `themes.py`, `style_full.css`, `ui_assets.py`: interface and assets.
- `core.lua`, `features.lua`, `textvm.lua`, `adaptive.lua`, `link.lua`, `main_full.lua`: runtime logic.
- `artwork/edition-front/`: approved custom front-facing edition emblems.

Font sourcing uses the pinned companion examples. `assets/OFL.txt` is copied with the font. Most game graphics are decoded at runtime; generated panel and Falzar Beast resources retain CAPCOM rights.

## Runtime Testing

Use the [official companion documentation](https://gbaduo.com/docs/first-pack) and [simulator](https://github.com/khumam/gba-duo-companion-simulator), then import into GBA-Duo on hardware. The original local runtime harness used an owned ROM and initial-game RAM snapshots, plus deliberately modified in-memory fixtures to exercise branches. Those proprietary fixtures are not published; the public CI does not reproduce those tests. The sanitized reports in `docs/` document that coverage.

Keep ROMs, saves, screenshots with private data, emulator states and RAM snapshots out of commits and issues. The ignore rules are a guard, not a substitute for inspecting staged files.
