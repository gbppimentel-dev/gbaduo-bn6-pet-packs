# Feature Details

```text
FEATURE DETAILS · 0.9.4 / GREGAR + FALZAR
======================================

PET INTERFACE
  Cobalt Gregar / Scarlet Falzar shells, circuit substrate and Jersey 10 pixel display typography.
  Actual ROM PET icons, MegaMan/Lan portraits and highlighted navigation.
  Adaptive Now screen with context-specific actions.
  Eighteen-app command palette; chip code markers and artwork showcase.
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
  Exploration: original live Navi advice, Mission and Folder actions.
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
  Hides unposted requests by default. Settings can reveal the full ROM list.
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
  Links recipes to their P.A. chip description and artwork.

INVENTORY AND COLLECTION
  SubChip counts and per-item SubChip capacity.
  Owned key items and permanent-upgrade item counts.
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

READ-ONLY SCOPE
  GBA-Duo companion packs, format 2; exact USA rev0 ROM matching.
  Four updates per second. No memory-write permission or gameScript.
  No ROM patching, save edits, input injection or automatic purchasing.
  See TESTING.md for coverage and limitations.
```
