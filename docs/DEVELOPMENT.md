# Development

## Edit And Package Without A ROM

Python 3.9+ is sufficient. No emulator, proprietary data or Python package installation is required for this path.

```sh
python3 tools/validate.py
python3 tools/package.py
```

The editable pack trees are in `packs/bn6-gregar-pet/` and `packs/bn6-falzar-pet/`. ZIPs and checksums are written to `dist/`, with `manifest.json` at each archive root. A fixed ZIP timestamp and sorted paths make packaging repeatable within a Python/zlib toolchain. Local repack ZIP hashes may differ from the original Thor-tested release archives because the original build used different ZIP metadata. Their runtime file contents match; the release includes the exact originally installed ZIPs.

Validation checks manifest matching, format, entry points, 24 unique pages, navigation destinations, Lua module dependencies, tap-only memory-write declarations, required font licensing, PNG signatures and prohibited file types. CI performs these structural checks and packaging. It does **not** run the emulator or claim to verify RAM-dependent behavior.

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
- `layout_full.py`, `layout_experience.py`, `themes.py`, `style_full.css`, `experience.css`, `ui_assets.py`, `lcd_grid.py`: interface and assets.
- `core.lua`, `features.lua`, `textvm.lua`, `adaptive.lua`, `link.lua`, `experience.lua`, `controls.lua`, `live_map.lua`, `optimizer.lua`, `main_full.lua`: runtime logic.
- `artwork/edition-front/`: approved custom front-facing edition emblems.

Font sourcing uses the pinned companion examples. `assets/OFL.txt` is copied with the font. Most game graphics are decoded at runtime; generated map, panel and Falzar Beast resources retain CAPCOM rights.

## Runtime Testing

Use the [official companion documentation](https://gbaduo.com/docs/first-pack) and [simulator](https://github.com/khumam/gba-duo-companion-simulator), then import into GBA-Duo on hardware. The original local runtime harness used an owned ROM and initial-game RAM snapshots, plus deliberately modified in-memory fixtures to exercise branches. Those proprietary fixtures are not published; the public CI does not reproduce those tests. The sanitized reports in `docs/` document that coverage.

Keep ROMs, saves, screenshots with private data, emulator states and RAM snapshots out of commits and issues. The ignore rules are a guard, not a substitute for inspecting staged files.

## Maps And Owned Deck Planning

`map_assets.py` derives 108 variable-size two-layer base maps for each edition, selecting 4bpp or 8bpp from the ROM map header. `map_research.py` derives Mystery Data placement tables and named object types. Live pins read field actor coordinates; unknown gate locks remain explicitly unverified. Static terrain does not reflect every chapter-specific animated tile or object. No upper-screen camera patch is shipped.

`optimizer.lua` scans in batches, then compares four code-focused greedy proposals. It derives valid codes, chip MB/class, ownership and edition-specific integrity keys from the exact ROM. Apply validates a fresh snapshot and exchanges only target-folder chips with the Pack. A tap writes at most 124 bytes; rollback can write at most 248 bytes, below the host’s 256-byte limit. Each write is at most 60 bytes. No update-time writes, new chips, story flags, currency or SRAM writes are used. Public structural CI does not establish these RAM-dependent guarantees; the private runtime/emulator tests and native results are documented separately.
