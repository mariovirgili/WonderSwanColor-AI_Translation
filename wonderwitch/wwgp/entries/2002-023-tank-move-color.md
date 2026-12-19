# Tank Move Color

**WonderWitch Grand Prix 2002, entry No. 23**

Kuniharu Ogura · Tank maneuvering

> Guide a tank to the finish at the top of the screen and try to beat your time.

*Games · 1 FX*

## English patch

![Tank Move Color, English patch](img/Tank-Move-Color-World-WonderWitch-Unl.png)

- [Tank Move Color (WonderWitch) (EN v0.9).bps](../../patches/Tank%20Move%20Color%20(WonderWitch)%20(EN%20v0.9).bps) for the No-Intro dump `Tank Move Color (World) (WonderWitch) (Unl).wsc`

How to apply it, what is translated and the known issues: [WonderWitch patches](../../patches/README.md).

## Download from Qute (original archive)

- [tmove\_cr.LZH](http://wwgp.qute.co.jp/2002/entry/00023/tmove_cr.LZH) — Original package · 33.7 KiB

### Individual WonderWitch files (1)

A single FX file may need other resources. The original package keeps the files together.

- [tmove\_cr/tmove\_cr.fx](http://wwgp.qute.co.jp/2002/entry/00023/tmove_cr/tmove_cr.fx) — FX · 36.0 KiB

### More from Qute (1)

- [tmove\_cr/readme.txt](http://wwgp.qute.co.jp/2002/entry/00023/tmove_cr/readme.txt) — Original document · 1.7 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| tmove\_cr.LZH | `78c11c153240effad06acf623b2b0ba85b569f1bedb0b210ba27e9d1f4458456` |
| tmove\_cr.fx | `7d2de9babc583233534e1cf47db1ec6a081b3bf918255075933a65b7bcbdd6d2` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2002/allworks.htm)
- [Collection ZIP · 2002 · Games](http://wwgp.qute.co.jp/2002/entry/wwgp2002_game_entry.zip)

## English reading copies

- [tmove\_cr/readme.txt](#tmove-cr-readme-txt)

<a id="tmove-cr-readme-txt"></a>

### tmove\_cr/readme.txt

[Original on Qute](http://wwgp.qute.co.jp/2002/entry/00023/tmove_cr/readme.txt) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Tank Move Color  /  readme.txt  
English reference translation  /  WWGP 2002-23

Title:Tasking Move Color  
Works genre :Action(Game)

About the author  
Kuniharu Kokura (Ogra Kunihal)  
&nbsp;ogura@green.an.egg.or.jp

How to use  
Transfer the tmove\_cr.fx file to the Witch cartridge.  
To run, the sound.il must be forwarded.  
When compiling, you need the il\_sound.h file.

Controls  
· Title  
START — Quit game  
Other keys: Game Start  
· Game  
Y2+X2: Forward  
Y4+X4:Prog  
Y2+X4: Left turn of the tank  
Y4+X2: Right turn on the tank  
Y1: Time part display/Hide switch  
B:Restart  
START — Quit game

System requirements  
WonderSwan Color  
OS version: 1.1.4

Concept  
Using WonderSwan’s key placement, we will reproduce the operation in the same way as the remote control tank in the model.

The game is intended for the game to be able to reach the goal (the top of the screen is the goal) quickly by operating the game. It is a time attack game that is a taste. Record time is saved in /ram0/ tmove.dat file and the record time is displayed on the title screen.

As a feature, the speed of the vehicle is different depending on the map of the tank. (The road is the fastest, the trees and lakes are the slowest) Speed status can be determined by the color of the screen (blue is the fastest, yellow is slightly slow, red is the slowest).  
It is a point to how fast it is to get in consideration of this (i.e., some places may be faster than moving on the road, but there may be a faster place to shortcut a slower lake.) especially when you go to this point).

Highlights  
Scrolling processing of one dot by one dot in a wide area map (sizes 100 x 50 with 16 x 16 characters).  
Also, the point that the screen is not scrolled at the end, and the character is switched to move.

Technical notes  
None.

---

[← WWGP catalogue](../README.md)
