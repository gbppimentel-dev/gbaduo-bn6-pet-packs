# Third-Party Notices

This is an unofficial fan-made **GBA-Duo companion pack** project, unaffiliated with CAPCOM or the GBA-Duo authors.

## Mega Man Battle Network 6

Mega Man, MegaMan.EXE, Gregar, Falzar, their likenesses, game graphics, text and trademarks belong to CAPCOM and their respective owners. No ROM, save, RAM dump or emulator is distributed. Most game text and character graphics are decoded from the user's matching ROM at runtime. The packs include 108 base-terrain map images per edition, six tiny game-derived normal-panel textures and a composited Falzar Beast sprite; those assets and screenshots containing game graphics are **not** relicensed under this repository's MIT license.

The front-facing edition emblems are custom AI-generated interpretations based on Cybeast references, not authentic original game icons. They identify the edition, separately from the player's current form. The circuit substrate and layout/style implementation are original project work.

## Jersey 10

Jersey 10 is distributed under SIL Open Font License 1.1. Copyright 2023 The Soft Type Project Authors. The supplied upstream notice also credits the Silkscreen Project Authors. The full notice and license accompany the font in each pack at `assets/OFL.txt`. Source: https://github.com/scfried/soft-type-jersey

## Binary-Format Research

- [bn6f](https://github.com/dism-exe/bn6f), dism-exe and contributors: character encoding, game structures and disassembly references. Reference commit `d57c1968d27452de1042eff78b5dfbf124922666`. No full disassembly is vendored here; generated character/structure mappings are used by the packs.
- [TextPet](https://github.com/Prof9/TextPet), Prof. 9 and contributors: Battle Network 6 text command schema, used to generate `opcodes.lua`. MIT license; full copyright and license in [docs/TextPet-LICENSE.txt](docs/TextPet-LICENSE.txt). Reference commit `6c6d70561290b42d8261f6d76b03051d534c7032`.
- [Tango](https://github.com/tangobattle/tango): supplementary game-structure research reference. No Tango binary is included.

## Host Application and Examples

- [GBA-Duo](https://github.com/khumam/gba-duo) by khumam: required host application, distributed separately. Development reference commit `af1e6a8f176fb06ca79be45e2cfac3bafa2fdcdb`.
- [GBA-Duo companions](https://github.com/khumam/gba-duo-companions): companion examples and font sourcing. Reference commit `02abd95fc04749739ef2c3670fcc2ac8123437bb`.
- [GBA-Duo companion simulator](https://github.com/khumam/gba-duo-companion-simulator): local rendering reference. Reference commit `f68072a9d2930e2b9048fe5e625065585669bd71`.

These projects are credited as references and dependencies, not represented as authors or endorsers of these packs. The original-code license does not grant rights to third-party material.
