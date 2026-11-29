# Testing And Limits · v0.11.1

Test date: **2026-11-30**. Native host: **GBA-Duo 1.0.3 / versionCode 20**, AYN Thor.

## v0.11.1 Local Checks

The map-icon/background refinement and pinned in-game menu strip passed local runtime and browser checks. The actual Lua menu action opened ChipFolder, SubChip, Navi and Save in both owned-ROM local mGBA sessions and returned to the exact field coordinates. Permission denial, partial-write rollback, PET/save disabled flags, dialogue, battle and fade guards passed. Menu entry writes 41 bytes on an explicit tap; Save opens the original confirmation and does not confirm it. **v0.11.1 hardware testing is left to the user; no further Thor UI testing was performed.**

## v0.11.0 Native Device Checks

Both final pack trees were installed with the existing game profiles preserved. All 139 installed files per edition matched the release ZIP contents on readback. The original packs, both BN6 profiles and host preferences were backed up privately. A checkpoint was made in a previously empty state slot before writes; no manual in-game SAVE was issued during testing.

Falzar: verified startup/standby, 20-app grid, Classic LCD, redesigned inner workspaces, a real Central Area 2 map with live player/NPC/Mystery Data pins, native map zoom, owned-chip proposal, Save Preset and Undo. The saved proposal was independently visible in BN6’s own ChipFolder menu. Undo reported restoration of the previous folder and Pack counts. The pre-update checkpoint was retained and restored after testing.

Gregar: verified the correct BR5E standby, 20-app grid, live Lan’s Room map and player pin, owned-chip proposal, Save & Equip, and Undo using a temporary fresh-game save fixture derived from the owned ROM. The native host write-permission prompt was confirmed, Save & Equip succeeded, and Undo reported restoration. The original profile was restored after testing. This is native fixture coverage, not a Gregar playthrough. Screenshots are native captures unless labeled local preview. Opening a page is not an exhaustive game-state certification.

## Local Runtime And Live Emulator Checks

All **24 pages per edition** executed under a one-million-Lua-instruction guard. The 48-page browser UI sweep checked visible assets, navigation, mission tabs, persistent chip selection and horizontal overflow. Map pin selection, zoom state, owned-chip planning and P.A. ingredient artwork were checked interactively. No browser errors or horizontal overflow were found.

Fixtures exercised original advice flag branches; all 35 request briefs and status transitions; P.A. ingredient/code rules; Cross/Beast unlocks; battle pointers/HP/gauge/form/navigation; relocated toolkit pointers; direct-shop stock/prices/budgets/locations; adaptive contexts; recap expiry/rollback; title/offline/corrupt guards; control refusal; map projection, item filtering, battle/loading guards; and all 108 map image assets per edition. These are deterministic local checks, not end-to-end playthroughs.

Owned-deck tests verified exact chip conservation across Pack and all folders, copy/class limits, stale-plan refusal, denied writes, rollback after a partial write refusal, and exact undo. A large synthetic collection stayed below 176,000 Lua instructions per update. C-side work also consumes native host budget; local instruction counts are not Android timing measurements. On fresh games in a running local mGBA emulator, both editions retained applied presets after 240 frames and restored the original folder/Pack after Undo plus 120 frames. Regular/Buster/Practice Heal controls were also exercised in local live mGBA.

Terrain decoding was compared with real emulated room frames. Real Net-area testing then caught and corrected the distinct 4bpp background format; room maps use the header-selected 8bpp path. Static terrain excludes movable room furniture, actors, animated effects and chapter-specific objects.

Public CI validates distributable structure and packaging without ROMs. It does not reproduce the private ROM/RAM or device tests. Sanitized reports accompany this document; private ROMs, RAM, saves, checkpoints, device access helpers and credentials are excluded.

## Limits

- No full-game playthrough, every-map hardware certification, late-game gate audit or prolonged battery/performance study.
- Map terrain is static. Live pins identify loaded visible actors/objects. Some NPCs remain generic; unknown gate locks are labeled unverified. An inactive item site may be collected or not spawned. This is not a guaranteed shortest-path quest navigator.
- Map zoom/pan affects the companion. **Upper-screen game-camera zoom-out is not implemented**: the current host renderer does not directly represent BN6’s flat variable-stride backgrounds as a compatible Wide world.
- The deck planner compares code-focused greedy proposals; it is not a guaranteed globally optimal deck, P.A.-specialist solver or enemy-specific strategy. Save Preset writes an unlocked actual game folder, not an unlimited named-preset bank. The current pool excludes chips in other folders. Use in-game SAVE for persistence.
- Original advice supports known text/flag conditions; partial results are labeled. It is not an independent complete walkthrough.
- Battle terrain/ownership, enemy AI and precise loot forecasts are not modeled. Draw odds exclude Regular/Tag forcing; the damage calculator is simplified.
- Shop locations span story chapters and may be inaccessible now. Item capacity restrictions are not fully modeled. Chip Order is separate from direct-shop stock.
- Session journals and undo state reset on pack reload or game-time rollback. Extra ROM content visibility does not unlock it.
- Game controls are explicit assists. They require host permission and free-field guards; no automatic writes, chip grants, story/currency edits, automatic purchases or SRAM edits are included.
