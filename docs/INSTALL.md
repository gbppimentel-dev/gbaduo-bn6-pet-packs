# Installation

These are **GBA-Duo companion packs**, not APKs. They require GBA-Duo and a matching user-supplied ROM. Native verification used GBA-Duo 1.0.3 on AYN Thor.

## Choose The Correct ZIP

| File | ROM CRC32 | Game Code |
| --- | --- | --- |
| `bn6-gregar-pet-0.11.1.zip` | `79452182` | `BR5E` |
| `bn6-falzar-pet-0.11.1.zip` | `DEE6F2A9` | `BR6E` |

Both are USA Revision 0. Download from [GitHub Releases](https://github.com/gbppimentel-dev/gbaduo-bn6-pet-packs/releases/tag/v0.11.1). `SHA256SUMS` verifies the downloaded ZIPs; the CRC32 above identifies the ROM, not the ZIP.

## Import And Assign

1. Add your ROM to GBA-Duo's library and grant access to its folder.
2. Select that game and open the Companion pack picker (puzzle-piece control).
3. Choose **Import pack**, select the downloaded ZIP, and assign the imported pack to the game. Do not extract the ZIP or import GitHub's source-code archive.
4. Launch the game. The upper screen runs the game; the companion appears on the second screen. Start or continue a session to leave PET Standby.
5. Features and locked-content views default on. In Settings choose Classic, Soft or Clean for the companion LCD appearance. Enable GBA-Duo’s game-write permission when you want to use game controls.
6. Use **Now**, **Mission** and **Apps** for primary navigation. Settings controls spoiler visibility and automatic battle navigation.

Repeat for the other edition if desired. Each pack matches its own exact ROM; assignment for one game does not assign the other.

## Updates

Import the new edition ZIP and confirm the assigned version. Importing a pack does not change your game. Explicit game-control taps can change RAM; GBA-Duo manages write permission and its Before pack changes checkpoint. Use the game’s SAVE command to persist a deck. Keep your normal emulator save backups before changing an emulator or its storage layout.

## Troubleshooting

- **Pack absent from matching choices:** verify the edition and ROM CRC32. Renaming a file does not change its CRC.
- **Standby at the title screen:** expected. Start/continue play and allow the next companion ticks. A mismatched or unavailable game session is guarded instead of being treated as valid memory.
- **Unsupported advice:** a game text command/condition may not be fully implemented. The pack labels partial results; use the game's own L-button advice as the reference.
- **Locked requests/forms missing:** check the spoiler visibility setting and actual unlock progress. Some ROM content is inaccessible in the original USA releases.
- **Battle field differs from the game:** the diagram represents actor positions, not terrain or territory.
- **Shop location not reachable:** location entries are NPC-script references across chapters, not promises of current access. Chip Order is a separate context, not direct-shop stock.

## Launcher Shortcuts

A launcher forwarder is optional and is not part of these pack ZIPs. It should open the user's own ROM through GBA-Duo, which manages pack assignment and game saves. This repository does not include a device-specific launcher APK, signing key or ROM. On the development Thor, Gregar and Falzar entries were added to **Game Boy Advance → Dual Screen**; that device setup is separate from installing the public packs.

## Build A Game Folder

Open Apps → Deck Builder. Choose Balanced, Power or Survival and an unlocked editable Folder 1/2. Wait for the owned-chip scan, then scroll the proposed chip list before choosing Save Preset or Save & Equip. A locked Folder 2 is refused. Extra folders are never targets. Save changes the real folder and returns displaced chips to the Pack; it does not grant chips. Collecting chips or editing a folder invalidates the preview: tap Rescan & Build. Undo Last Apply is available while touched data still matches. Use the game’s SAVE command when you want the change to persist.

Open Apps → Live Map while in the field. Scan Area resets to the whole area; +/− and pinch/drag inspect the companion map. Scroll below it for filters, the legend and point details. This does not zoom out the upper game screen.

Now’s pinned quick-menu buttons open BN6’s actual upper-screen menus. Use B to return to the field before choosing another menu. Save opens the original game confirmation; confirm or cancel it there.
