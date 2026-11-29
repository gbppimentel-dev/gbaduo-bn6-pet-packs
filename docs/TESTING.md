# Testing And Limits · v0.9.4

Test date: **2026-11-30**. Native host: **GBA-Duo 1.0.3 / versionCode 20**, AYN Thor.

## Native Device Checks

Both edition ZIPs were imported and assigned; copied ZIP hashes matched the local release artifacts. Verified startup-to-live, neutral silver header, approved compact edition container, correct current-form HP art in Normal field state, and all **18 app destinations per edition**. Native captures are in `images/`. No companion errors or application crashes were observed during these checks.

The full interface has 22 pages, including nested detail pages. Opening the 18 app destinations is not a claim that every nested state or game chapter was tested on hardware.

The later launcher check confirmed both Dual Screen ROM paths open their edition-specific standby pack. GBA-Duo identifies storage by ROM CRC; filenames and shortcut paths are not treated as independent save identities. No manual game-save or save-state commands were issued. Automatic emulator state behavior was not audited.

## Local Runtime Fixtures

All 22 pages executed against each edition's initial-game ROM/RAM under a one-million-Lua-instruction guard. Additional fixtures exercised advice flag branches; 35 request texts and status transitions; P.A. ingredient/code rules; Cross/Beast unlock flags; battle actor pointers, HP, gauge, form and UI navigation; relocated toolkit pointers; direct-shop IDs, stock, prices, budgets and locations; six adaptive contexts; recap expiry/rollback; and title/offline/corrupt guards.

These are local deterministic checks, including synthetic memory edits in the harness, **not end-to-end playthroughs**. See [local-fixture-results.json](local-fixture-results.json). The recorded wall times and memory read counts are host-harness observations, not Android CPU, frame-time or battery measurements. See [device-test-results.json](device-test-results.json) for the separate native test summary.

## Limits

- Live combat, later quest progression, shopping and recap transitions were not exhaustively retested on Thor. No full-game playthrough or prolonged-session performance study was completed.
- Navi advice evaluates supported original-game text/flag logic. Partial results are labeled. It is not a separately authored walkthrough or a guarantee of the next required action in every state.
- The battle display shows actor positions, not dynamic terrain, current panel ownership, enemy AI prediction or exact loot forecasts.
- Shop locations are script references across story chapters; vendors and routes may not currently be reachable. Some item-capacity restrictions are not modeled. Chip Order is excluded from direct-shop stock.
- The atlas is a room/warp reference, not a complete navigable map. Stored arrival coordinates are not live walking positions.
- Session events are an in-memory 40-entry journal; reloading the pack or rolling game time back resets it.
- Draw probabilities exclude Regular/Tag forcing. The damage calculator is a simple model and does not implement every special chip mechanic.
- Extra ROM jobs or chips can be inaccessible in the original USA games. Spoiler visibility does not unlock them.
- No Wide-mode certification, cloud sync, save editing, cheats or automatic game inputs.
