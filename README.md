# GBA-Duo Packs · Battle Network 6 Advanced PET

Two **GBA-Duo companion packs** for **Mega Man Battle Network 6: Cybeast Gregar / Cybeast Falzar**. Turn the second screen into a live Advanced PET: mission advice, request progress, chip research, area maps, owned-chip deck building, Navi status and battle telemetry.

These packs run inside [GBA-Duo](https://gbaduo.com/). They are not standalone emulators, Android applications or ROM patches. Bring your own matching ROM. **No ROMs or saves are included.**

**[Download v0.11.1](https://github.com/gbppimentel-dev/gbaduo-bn6-pet-packs/releases/tag/v0.11.1)** · [Installation](docs/INSTALL.md) · [Feature Details](docs/FEATURES.md) · [Testing & Limits](docs/TESTING.md) · [Build & Edit](docs/DEVELOPMENT.md)

| Gregar · Cobalt / Navy | Falzar · Scarlet / Deep Red |
| --- | --- |
| ![Gregar PET on AYN Thor](docs/images/gregar-live.png) | ![Falzar PET on AYN Thor](docs/images/falzar-live.png) |
| ![Gregar app menu](docs/images/gregar-apps.png) | ![Falzar app menu](docs/images/falzar-apps.png) |

Native AYN Thor v0.11.0 baseline captures, not design mockups. The compact front-facing Cybeast emblems identify the **game edition**; the art beside HP identifies the **current Navi form**. Edition emblems are custom AI-generated interpretations. Other game graphics are largely decoded from your ROM at runtime.

## Compatibility

| Pack | Supported ROM | Game Code | CRC32 |
| --- | --- | --- | --- |
| Gregar Advanced PET | USA, Revision 0 | `BR5E` | `79452182` |
| Falzar Advanced PET | USA, Revision 0 | `BR6E` | `DEE6F2A9` |

Pack format 3 · version **0.11.1** · four updates per second. Tested with **GBA-Duo 1.0.3 (versionCode 20)** on AYN Thor. Other regions, revisions, translations, randomizers and ROM hacks are unsupported. Exact CRC matching and runtime game-code/revision guards help prevent invalid reads.

## What It Does

- **Adaptive Now:** Exploration, Battle, Recovery, Request Report-Back, Shopping and Recap contexts, with relevant shortcuts. Optional automatic battle-page entry returns to your previous page.
- **Mission Control:** Reads the game's own L-button Navi advice, evaluates supported flag branches, and shows the flags behind the recommendation. Partial advice is labeled.
- **Request BBS:** Tracks posted, accepted, objective-met and completed states separately. Includes 35 decoded non-placeholder request briefs and client locations.
- **Chip Workspace:** Persistent chip cards, cursor lists, folders, Regular/Tag markers, original descriptions and art, stock by code, missing-chip filters, folder composition and draw probabilities.
- **Program Advances:** Actual ROM recipes, ordered ingredients, code compatibility, missing pieces and execution flags.
- **Navi & Battle:** NaviCust grid, installed programs, stats, Cross/Beast unlocks, current form, HP, enemies, gauge, Beast turns and actor positions.
- **Shop Scout:** 94 inventory rows across 18 direct shops per edition, live stock, wallet shortfalls and map references.
- **Live Area Map:** 108 base-terrain maps per edition, live player/NPC/pickup/object pins, known gate labels, item-site references, filters and companion-map zoom/pan.
- **Owned Deck Builder:** Balanced, Power and Survival proposals, editable Folder 1/2 targets, Save Preset, Save & Equip and guarded Undo. Uses chips you actually own and conserves Pack + folder totals.
- **LCD Screen:** Classic (default), Soft and Clean companion display modes. Classic approximates the host LCD-grid look with a tiled pixel mask.
- **Collection & Tools:** Inventory, upgrades, room directory, warp references, session journal, flag inspection, damage calculator and field guide.

There are **24 pages**, with **20 app destinations** in the Apps menu. See [the feature guide](docs/FEATURES.md) for behavior and qualifications.

## Latest UI Refinements

Map letters are replaced by MegaMan’s portrait, NPC speech bubbles, colored Mystery Data cubes, locks, gates and object icons over a circuit-pattern backdrop. Now’s duplicate Mission shortcut is replaced by a pinned **ChipFolder / SubChip / Navi / Save** strip that opens the actual game menus. Save stops at the game’s own confirmation. These actions require free-field MegaMan and the host write permission.

## Maps And Owned Decks

| Updated Map Icons And Background | Pinned In-Game Menu Buttons |
| --- | --- |
| ![v0.11.1 local map preview](docs/images/falzar-map-v0111.png) | ![v0.11.1 local Now preview](docs/images/falzar-now-v0111.png) |

v0.11.1 local previews; hardware testing is left to the user.

## Install

1. Install GBA-Duo and add your matching ROM.
2. Download the matching `bn6-*-pet-0.11.1.zip` from [Releases](https://github.com/gbppimentel-dev/gbaduo-bn6-pet-packs/releases/tag/v0.11.1).
3. Select the game in GBA-Duo, open its Companion pack picker, choose **Import pack**, and select the ZIP. Keep it zipped.
4. Assign the imported edition pack, then launch the game. The PET shows its standby screen until a readable game session starts.

Full views, filters, locked-content visibility, adaptive battle navigation and game controls default **on**. Game writes require GBA-Duo’s separate permission. **Nothing writes automatically**: deck saves, Regular-chip changes, Practice Heal and Buster adjustments run only when tapped, with field/conversation/cutscene guards. No game script or ROM patch is installed. Deck saving changes the actual game folder in RAM; use the game’s SAVE command for persistence. Practice assists are explicitly labeled.

## Validation And Known Limits

The v0.11.0 hardware baseline covers both editions on Thor. v0.11.1 map/Now refinements and game-menu actions were checked locally; hardware testing is left to the user. In the prior native pass, startup-to-live, approved styling, current-form HP art and the 20-app grid, live Net map and owned deck save/undo were checked. All 24 pages and synthetic state transitions also passed local ROM/RAM-fixture checks. [Testing details](docs/TESTING.md) distinguish those checks from native gameplay coverage.

Late-game maps, gate conditions, combat, vendor transitions and recap transitions have not been exhaustively tested on hardware. Map terrain is static; moving pins are live. Unknown gate locks are labeled unverified. Zoom affects the companion map; upper-screen game-camera zoom is not implemented. The deck planner is a code-focused heuristic, not a guaranteed best deck for every enemy. The battle field is a **position diagram**, without dynamic terrain or panel ownership. Navi advice is not a complete independent walkthrough; session history resets on reload. This remains a pre-1.0 release.

## Development And Credits

Edit the ready-to-run source in `packs/`, then run `python3 tools/validate.py` and `python3 tools/package.py`. Packaging needs Python 3.9+ and **does not require a ROM**. Optional ROM-derived generation is documented in [Development](docs/DEVELOPMENT.md).

Based on the [GBA-Duo pack format](https://gbaduo.com/docs/first-pack), with binary-format research from bn6f, TextPet and Tango. Jersey 10 uses SIL OFL 1.1. CAPCOM owns the game characters, graphics and trademarks. See [Third-Party Notices](THIRD_PARTY_NOTICES.md); the [MIT license](LICENSE) covers original code and documentation, with third-party material excluded.

For bug reports, include pack version, edition, ROM CRC32, GBA-Duo version, current area and reproduction steps. Please do not upload ROMs, saves or RAM dumps to public issues.

## Repository Guide

| Path | Purpose |
| --- | --- |
| [packs/](packs/) | Gregar and Falzar companion pack source and assets |
| [docs/INSTALL.md](docs/INSTALL.md) | Installation and forwarder setup |
| [docs/FEATURES.md](docs/FEATURES.md) | Feature reference |
| [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md) | Pack architecture and local development |
| [docs/TESTING.md](docs/TESTING.md) | Validation procedure and limits |
