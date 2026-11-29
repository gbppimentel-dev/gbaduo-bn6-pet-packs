# Feature Details

```text
FEATURE DETAILS · 0.11.0 / GREGAR + FALZAR
======================================

PET INTERFACE
  Cobalt Gregar / Scarlet Falzar shells, circuit substrate and Jersey 10 pixel display typography.
  Actual ROM PET icons, MegaMan/Lan portraits and highlighted navigation.
  Adaptive Now screen with context-specific actions.
  Twenty-app command palette; chip code markers and artwork showcase.
  Dedicated mission briefing panel, tactical battle layout and NaviCust workspace.
  Cobalt Gregar and scarlet Falzar palettes with gold accents. Native pack widgets and supported CSS.

EDITION ARTWORK AND FIELD
  Real Gregar/Falzar Beast Out identity art; cobalt/navy Gregar and scarlet/deep-red Falzar palettes.
  Cross Forms / Beast Fusions tabs, selected-state styling and 23 form resources.
  Cross Beast galleries respect both Cross and Beast Out unlock flags.
  11 linked Navi sprite references and live combat-form artwork.
  Native normal-panel textures, current-form marker and numbered enemy targets.
  Field remains a position diagram; dynamic terrain and ownership are not read.
  Menu artwork is alpha-trimmed and centered in shared fixed-size icon wells.
  Pixel bounds and rendered centering are checked in both editions.

FULL EDITION COLOR SYSTEMS
  Gregar: cobalt/navy from the original title, gold accents and light panels.
  Falzar: scarlet/deep red from the original title, gold accents and silver panels.
  Full palettes apply to all menus, rows, cards, panels and navigation.
  Warning/recovery and request-complete states retain semantic colors.
  34 text/background color pairs checked; game artwork is never recolored.

ADAPTIVE NOW
  Exploration: original live Navi advice, contextual actions and a fixed in-game menu strip.
  Battle: live HP, form, Beast turns, positions, enemy HP and Custom Gauge.
  Recovery: 25% HP threshold, recovery counts, inventory and recovery shop filter.
  Requests: active + goal-met + not completed surfaces the report-back brief.
  Shopping: actual shop subsystem and vendor ID; missing chips, prices and budget.
  Chip Order: Library/Folder shortcuts without claiming direct-shop stock.
  Recap: observed HP/wallet deltas; dismissible and expires after 600 game frames.
  Low HP outranks recap. Browse pages stay put unless Auto Battle is enabled.
  Context actions fit on the sampled physical viewport without scrolling.
  Real menu symbols and mugshots are decoded from ROM at runtime via gfx.sprite.
  Native startup, initial-game UI and app-menu checks completed on Thor.
  Adaptive battle/shop/recap transitions retain local fixture coverage.

MISSION CONTROL
  Reads the game's actual L-button advice archive for the current area,
  hint bank, script and story progress. Evaluates its supported conditions
  against live event flags. Shows the flags used to select the advice.
  Changes its recommendation when the game's flag branch changes.
  Lists active requests alongside the story advice.
  Explicitly labels partial or unavailable advice instead of inventing steps.

REQUEST BBS
  Tracks posted, new, accepted, objective-met and completed flags separately.
  Distinguishes ACTIVE, REPORT BACK and COMPLETE.
  Decodes all 35 non-placeholder request briefs, names, ranks and client locations.
  Decodes literal chip requirements and codes in the briefs.
  Reveals all non-placeholder requests by default; flags still distinguish unavailable jobs.
  Marks the extra ROM jobs that may be inaccessible in the original USA release.

FOLDER AND CHIP RESEARCH
  Three folder views, limited to unlocked folders on the main folder screen.
  Equipped-folder label, Regular-chip marker and Tag-chip markers.
  Tappable chip details: name, code, MB, damage, class, element, library number.
  Original ROM descriptions, artwork and correctly paletted small icons.
  Available codes and separate stock counts per code.
  Distinguishes copies in the Pack from copies in folders.
  Library filters: all, missing, owned, P.A.; class; code; alphabet group.
  Alphabetical pagination, including tradable opposite-roster USA chips.
  Registered chip flags and executed P.A. flags use their separate banks.

FOLDER LAB
  Standard/Mega/Giga counts versus the current Mega/Giga limits.
  Letter distribution, wildcard count, distinct letters and duplicate chips.
  Total folder MB and mean printed damage of damaging chips.
  Composition warnings and Regular/Tag-aware display.
  Selected-chip draw probabilities for 5 through 10 random draws.
  Probability model explicitly excludes Regular/Tag forcing.

PROGRAM ADVANCE WORKSHOP
  Reads the actual ROM recipe table, including alternate ingredient recipes.
  Shows required ingredients in order, matching-code/consecutive-code rules,
  missing ingredient counts and code compatibility with the selected folder.
  Checks repeated-chip recipes with the game's one-wildcard restriction.
  Shows FOLDER READY only for ingredient- and code-compatible recipes.
  Reads persistent P.A. execution flags (0x1F60 + P.A. offset).
  Hides ingredient-incompatible USA recipes unless unposted content is revealed.
  Links recipes to their P.A. chip description. Blank violet P.A. art is replaced by the first ingredient’s actual chip artwork, labeled as such.

INVENTORY AND COLLECTION
  SubChip counts and per-item SubChip capacity.
  Named key items and permanent-upgrade item counts, including zero quantities.
  HP Memories, expansion memory, RegUP 1/2/3 and SubMemory counts.
  Base/effective HP, HP bonus, Regular memory and unlocked-folder count.
  Chip-ID collection counters and request progress.

NAVI CUSTOMIZER AND NAVI STATUS
  Materialized 7x7 grid, including the outside margin and command line.
  Installed parts, actual part colors and ROM program descriptions.
  Placement slot, coordinates, rotation and compressed/uncompressed state.
  Live Attack/Rapid/Charge, Custom/Mega/Giga limits and HP values.
  FloatShoes, AirShoes, UnderShirt, SuperArmor and Humor indicators.
  Selected HP, Custom, emotion and movement bug indicators.
  Version-specific Cross unlock flags and permanent Beast Out unlock.

BATTLE TELEMETRY
  Detects actual field battle subsystem, not leftover battle memory.
  Uses the game's live actor pointer lists, excluding unrelated objects.
  Live player HP, named enemies, enemy HP bars and actor positions.
  Enemy names use the game's virus/Navi name-table selection rule.
  Custom gauge, transformation, Beast turn counter and raw mood value.
  Position diagram. It does not claim to show terrain or current panel ownership.
  Optional automatic battle-page entry and return to the previous PET page.
  Status page switches to live battle HP while combat is active.

ATLAS, JOURNAL AND INSPECTION
  ROM room-name directory by real/cyberworld area group.
  Current-room marker and current area's warp destination table.
  Warp destinations are not claimed to be currently unlocked routes.
  Stored arrival coordinates; not falsely presented as live walking coordinates.
  Session game time, battles entered and net Zenny/BugFrags.
  Area transitions, story changes, battle starts/ends, currency changes,
  acquired upgrades, request completions and Navi unlocks in a 40-event journal.
  Read-only event flag browser and live toolkit pointer inspector.
  Session journal resets on pack reload or loading an earlier game time.

PLANNING AND SETTINGS
  Selected-chip damage calculator: boost, hit count, Synchro and weakness toggles.
  Describes the simple formula's limits for special chip mechanics.
  Field guide for chip chains, elements, NaviCust and USA-specific content.
  Spoiler visibility and auto-battle page switches are optional.
  Persistent STATUS / MISSION / APPS navigation and separate version palettes.

SHOP SCOUT
  94 ROM inventory rows across 18 direct shops in each version.
  Missing chips, selected chip offers, upgrade items and full inventory views.
  Zenny/BugFrag prices with live wallet shortfalls and budget checks.
  Follows the live shop toolkit pointer; finite, unlimited and unavailable stock.
  Checks the MegaMan-only HP-memory restriction and separates library flags.
  All 18 shops have NPC-script map references; current-area references sort first.
  Locations are references across chapters, not a claim that a vendor is present
  or reachable now. Shared shop stock can have more than one location reference.
  Chip details show direct shop offers. No automatic purchasing or inputs.
  Chip Order excluded; item capacity restrictions are not fully modeled.

RUNTIME SCOPE
  GBA-Duo companion packs, format 3; exact USA rev0 ROM matching.
  Four updates per second. Optional tap-only memory-write permission; no gameScript.
  No ROM patching, automatic writes, input injection or automatic purchasing.
  See TESTING.md for coverage and limitations.

NEW IN 0.11.0
  All views, locked-content visibility, filters, game controls and Auto Battle default ON.
  Locked-content visibility reveals reference information; it does not unlock game content.
  Redesigned inner apps: illustrated headers, tabbed mission briefs, request tickets,
  persistent chip cards and selectable lists, supply cards and recipe ingredient artwork.
  P.A. Lab uses the shared centered PET book symbol.
  Companion LCD: Classic by default, Soft or Clean. This is a screen texture, not the game shader.

LIVE AREA MAP
  108 ROM-derived base maps per edition, with header-selected 4bpp/8bpp decoding.
  Live field player coordinates; visible NPC, Mystery Data and map-object pins.
  Purple Mystery Data indicates an Unlocker is required.
  Known gate/object names where verified; unknown gate locks are explicitly unverified.
  Inactive Mystery Data sites are references, not promises of uncollected loot.
  Filters for NPCs, items and objects start ON. Tap pins or the point list for details.
  Scan Area shows the whole map. Zoom and pinch/drag affect only the companion map.
  No upper-screen camera zoom-out patch is included.
  Terrain is static: animated tiles, background effects and chapter-specific objects can differ.

OWNED DECK BUILDER
  Balanced / Power / Survival heuristic plans, built from current Pack plus target-folder chips.
  Up to four primary-code proposals compared; code cohesion, damage, recovery and support scored.
  Exactly 30 chips; actual code availability, duplicate and Mega/Giga limits checked.
  Target unlocked editable Folder 1 or 2; other folders are excluded from the owned pool.
  Preview alone is read-only. Save Preset changes the actual game folder; Save & Equip also equips it.
  All chips are conserved. Displaced chips return to the Pack; no copies are granted.
  Current inventory/folder changes invalidate the proposal until Rescan & Build.
  Regular and Tags are preserved when their chips still exist; otherwise cleared.
  Undo restores the previous touched data if it has not changed since applying.
  Use the in-game SAVE command to persist changes. This is not a separate unlimited preset bank.

TAP-ONLY GAME CONTROLS
  GBA-Duo memory-write permission remains a separate host gate. No automatic writes.
  Set/Clear Regular chip, within Standard-chip/RegUP limits.
  Practice Heal: explicit no-consumption field HP assist.
  Attack/Rapid/Charge adjustments, levels 1–5, with session restore.
  Require free field, MegaMan, valid game data, no active conversation or cutscene.
  No chip grants, story-flag edits, currency edits, automatic purchases or SRAM writes.

```


## v0.11.1 Map And Now Refinements

Map markers use a MegaMan portrait, speech bubbles, blue/green data cubes, a purple locked-data cube, gate, object and inactive-site symbols. A low-contrast circuit backdrop replaces the Net map’s black void; terrain transparency preserves the paths. The legend and point list use the same symbols.

Now has a pinned ChipFolder / SubChip / Navi / Save strip that opens the actual game menus on the upper screen. Mission stays in primary navigation. Contextual request/recovery/shop actions remain. Game-menu actions require free-field MegaMan, no conversation/cutscene/fade, enabled PET access and host permission. Return to the field with B before opening another menu. Save opens the game’s confirmation and does not save automatically.
