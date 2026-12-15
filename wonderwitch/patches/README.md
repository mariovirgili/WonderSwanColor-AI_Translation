# WonderWitch English translation patches

English patches for WonderWitch titles of the No-Intro WonderSwan / WonderSwan Color sets. Each patch is made for the exact No-Intro dump named below. You must provide your own copy of the original Japanese dump to apply it.

| Title | System | Patch | Original dump (CRC32) | Patched (CRC32) |
| --- | --- | --- | --- | --- |
| Omiyage o Kaou! (Buy Souvenirs!) | WonderSwan | [`Omiyage o Kaou! (WonderWitch) (EN v0.9).bps`](Omiyage%20o%20Kaou!%20(WonderWitch)%20(EN%20v0.9).bps) | `Omiyage o Kaou! (World) (Ja) (WonderWitch) (Unl).ws` (22020909) | 2776E340 |
| Trap Trap | WonderSwan | [`Trap Trap (WonderWitch) (EN v0.9).bps`](Trap%20Trap%20(WonderWitch)%20(EN%20v0.9).bps) | `Trap Trap (World) (Ja) (WonderWitch) (Unl).ws` (2DF069A1) | 7295E023 |
| Poker | WonderSwan Color | [`Poker (WonderWitch) (EN v0.9).bps`](Poker%20(WonderWitch)%20(EN%20v0.9).bps) | `Poker (World) (Ja) (WonderWitch) (Unl).wsc` (727116FC) | ABD1D8B2 |

## How to patch

With Floating IPS, beat or ROM Patcher JS. On the command line:

    flips --apply "Omiyage o Kaou! (WonderWitch) (EN v0.9).bps" "Omiyage o Kaou! (World) (Ja) (WonderWitch) (Unl).ws" "Omiyage o Kaou! (WonderWitch) (EN v0.9).ws"
    flips --apply "Trap Trap (WonderWitch) (EN v0.9).bps" "Trap Trap (World) (Ja) (WonderWitch) (Unl).ws" "Trap Trap (WonderWitch) (EN v0.9).ws"
    flips --apply "Poker (WonderWitch) (EN v0.9).bps" "Poker (World) (Ja) (WonderWitch) (Unl).wsc" "Poker (WonderWitch) (EN v0.9).wsc"

You must provide your own copy of the original Japanese game to apply it.

You can also try the patched games in the browser with the web emulator: https://mariovirgili.github.io/wonderswan-web/

## What is translated

- **Omiyage o Kaou! ("Buy Souvenirs!")**, a running game: you travel from Tokyo across Japan, abroad and into space, buying a souvenir at each stop. The title screen, the HUD, game over, the 31 places and 31 souvenirs, the arrival, stage and ending messages.
- **Trap Trap**, a maze action game: the HUD (Time, Creds, Walls, Power, Speed), the stage select with the eight stage names, continue, credits and the closing screen.
- **Poker**, video poker: the title menu, the bet, Swap / Keep on the cards, the payout table, the hand names, the score and the high-score messages.

## How it was made

These programs draw their text with FreyaOS, the WonderWitch operating system, whose text routines show both Shift-JIS characters and ASCII letters as 8-pixel cells. Claude found every Shift-JIS string in the program area of each dump (the last 64 KiB hold FreyaOS and are left alone), translated it and wrote the English in place: one cell per letter, the same width in cells as the Japanese, and never more bytes than the space before the next string. Strings that overwrite each other on screen keep the original padding. The header checksum of the original dump is kept.

The translations were checked in an emulator (Beetle WonderSwan) by playing each game, and ChatGPT reviewed every line against the Japanese; Claude applied the corrections that were right and fit. /u/Gio-74 did only a final check.

The `tools` folder has the scripts: `strs.py` lists the Shift-JIS strings of a dump, `tr.py` holds the English for each string offset, and `apply.py` writes them into your own copy of a dump.

## Known issues

- Omiyage o Kaou!: the arrival and purchase screens and the ending were not reached in testing; their messages were kept within the original width.
- Trap Trap: the closing screen was not reached in testing.
