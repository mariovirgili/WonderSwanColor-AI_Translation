# Radius Theta

**WonderWitch Grand Prix 2003, entry No. 7**

Effect · Rotating action

> Rotate left and right with Y1 and X3. Avoid the small circles, collect the large ones and try the timed and survival modes.

*Games · WonderSwan / WonderSwan Color · 2 FX*

## English patch

![Radius Theta, English patch](img/Radius-Theta-World-WonderWitch-Unl.png)

- [Radius Theta (WonderWitch) (EN v0.9).bps](../../patches/Radius%20Theta%20(WonderWitch)%20(EN%20v0.9).bps) for the No-Intro dump `Radius Theta (World) (WonderWitch) (Unl).ws`

How to apply it, what is translated and the known issues: [WonderWitch patches](../../patches/README.md).

## Download from Qute (original archive)

- [rth100w.lzh](http://wwgp.qute.co.jp/2003/entries/entries/00007/rth100w.lzh) — Original package · 31.2 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| rth100w.lzh | `01f6a94dedeab9757d9295d100b8466d2227f94fd6e0ab451d4f59f423d15210` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2003/entries/index.html)
- [Collection ZIP · 2003 · All entries](http://wwgp.qute.co.jp/2003/entries/wwgp2003entry.zip)

## English reading copies

- [rth100w/README.HTM](#rth100w-readme-htm)
- [rth100w/RTHETA.HTM](#rth100w-rtheta-htm)
- [rth100w/GNP.TXT](#rth100w-gnp-txt)

<a id="rth100w-readme-htm"></a>

### rth100w/README.HTM

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

RADIUS THETA  
WWGP 2003 • Rotating action  
© 2002–2003 Effect • effect@msa.biglobe.ne.jp  
http://www2s.biglobe.ne.jp/~effect/index.cgi

HOW TO PLAY  
Transfer RTHETA.FX to /rom0/ and run it. At the title screen, press A to start or B to quit.  
Dodge the small circles and collect the large ones. The only controls are Y1 and X3, which turn your ship left and right.  
See the manual for the full rules and tips. See GNP.TXT for instructions on GNP.

SYSTEM REQUIREMENTS  
Designed for the monochrome WonderSwan. The display remains monochrome on WonderSwan Color and SwanCrystal.  
WonderWitch 1.1.2 • FreyaOS 1.2.0 • FreyaBIOS 1.0.0 • Meg 1.1.2  
SoundIL enables audio. You can play without it. Use the included GNP to enter your name.

CONCEPT  
It all started with the Virtual B•y. I wanted a game you could play after five seconds of explanation. Spin around and feel the speed as you slip past obstacles.

HIGHLIGHTS  
It does rotation, something the Swan supposedly can't do! The rules and controls are simple, with the sort of bare-bones graphics you could only get away with on the Witch.

TECHNICAL NOTES  
I suppose you could call it matrix math. It's only two dimensions, so I'm just multiplying by sine and cosine. I place objects in world coordinates and convert them to coordinates relative to the player's point of view. In 2D, of course. I only have to check for collisions around the player. The graphics are dots, so they don't need rotating. A couple of nice shortcuts.

SCREENSHOTS  
Title — Title screen and mode selection.  
Stage 1, first view — You can see the letter R.  
Stage 1, second view — I turned left. The R is tilted.  
Damage — Caught in a barrage.  
Survival — One collision and you're out.  
Countdown — Play against the clock.  
High score — The campaign high-score screen.

Effect • more amusement • more communication

<a id="rth100w-rtheta-htm"></a>

### rth100w/RTHETA.HTM

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

1.00 manual  
Author's website  
★★★★★★★★★★★★★★★★★★★★★★★★★★★★★★  
"R-R-R" (R-R)  
Ver1.00 2003/02/22  
(c)2002-03, Effect(effect@msa.biglobe.ne.jp).  
★★★★★★★★★★★★★★★★★★★★★★★★★★★★★★  
◆1.What is this?  
WonderWitch game "R"us Theta"  
While walking around the space,  
This is an action game that takes the target (large circle).  
Looks Shooting game poi, not shot.  
This is for black and white swan. It is also a mono-swan display on the color machine.  
◆2.Medium  
· rtheta.htm manual  
· rth100.png Image for screen description  
· rtheta.fx software  
Transfer "rtheta.fx" to /rom0/.  
SoundIL is a sound. It works even if it is not.  
· rth100.pts score file (automatically generated)  
Once you play, you can play /ram0/ to score file.  
· gnp.txt GNP (name input) manual  
· gnp.fx GNP (name input) software  
You can play with the name you entered using "gnp.fx".  
◆3.End method · Operation method  
Use the swan vertically.  
· End method  
Put the pose on START, and press B, return to the title screen.  
Press B on the title screen, exit.  
· In-game operation  
The operation is, Y1 and left turning, X3 is the right turning.  
"moving" is not "swivel". The direction of progress changes only.  
Always proceed at a constant speed in the direction of progress. Can not be accelerated.  
· Title screen  
Y2 · Y4 move cursor(\*) up and down.  
Y1 · You can change the item in Y3.  
Start game with A, B is the end of the game.  
The menu is from top to bottom, mode, mode options, and name.  
The name can be entered in gnp.fx.  
◆4. Rules  
· Basic rule  
While swelling meteorites and enemies, it is a game that takes targets.  
The direction of the target (large circle) is displayed in the left.  
I’m turning around the machine (Theta), and the symbol of the circle and the cross is very important.  
I can’t understand the distance by the direction.  
The conditions such as stage clear and game over are subject to mode.  
CampaignMode  
\<Theta\> is a self-development  
\<Target\> This is the purpose  
\<Scope\> Shows the target direction  
\<Metery stone · Enemy bullet\> will damage  
\<Score\> Current score  
\<Timer\> Getting the target  
(The display changes depending on the mode.)  
\<Shield\> Meteorites · Reduces when hitting the enemy bullet. When it becomes 0 game over  
\<Norma\> Take target and reduce. If 0 is set, clear  
· CampaignMode  
Stage mode.  
Take only the number of Norma (shown in the lower left) and proceed to the next side.  
shield (displayed in \* below left) is reduced when hitting meteorites or enemy bullets.  
If the shield disappears, it will be game over.  
· SurvivalMode (survival mode)  
This is a mode that becomes game over just one time to be meteorites or enemies.  
You can play for a few minutes until you hit the meteorite or enemy bullet.  
The number of targets and the elapsed time will appear in the bottom left of the screen.  
· CountDownMode (Countdown mode)  
Time-consuming mode.  
If the time you hold (shown in the bottom left) is lost, game over is.  
The time of holding is reduced when hitting meteorites or enemy bullets.  
Take targets and, taking time increases.  
◆5.Pick  
· Get used to operation  
Although it is a vertical shoe-like screen, the operation method is "swivel".  
First is confusing, please get used to it anyway.  
The narrow width of the screen is weak to the meteorite that suddenly appears from the side.  
If you move to a small envelop, you may be able to avoid it.  
· Induction of enemy bullets  
The enemy bullets always aim for their own.  
You can also use it to make a target.  
For example, just before the enemy bullets are released,  
If you hit the enemy, you can turn the target direction right away.  
Also, always, if you change the direction little by little,  
It is a decrease in suddenly hitting the enemy bullets.  
· Collision detection  
The judgment is small. It is almost watermarked except the center of the machine.  
You can also grate through the meteorites and enemies.  
However, if you are too aiming, you will be self-extinguished.  
◆6.Development Environment  
WonderWitch 1.1.2  
FreyaOS 1.2.0  
FreyaBIOS 1.0.0  
Meg 1.1.2  
WonderSwan mono  
model number LSI C-86 Ver. 3.5 for WonderWitch  
OS Windows98SE  
If the version of FreyaOS is old, it may not work well.  
If necessary, please upgrade.  
◆7. Terms of Use  
"freeware"  
"You can use it for free" in the range of goodwill.  
You can download and reprint the remodeling pads. The copyright is in Ef.  
Please make permission of the author to distribute the modification.  
◆8. History  
· 2002/07/10 Ver0.10  
First release.  
· 2002/08/22 Ver0.13  
Stage mode.  
· 2003/02/22 Ver1.00  
Official version. Survival, CountDown mode, score saving etc.  
◆9. Free talk  
It is finally finished version.  
With the sense of operation of the program, enjoy the difficulty that rises suddenly.  
impressions, high score reports, etc., wait.  
Theta is the specification.  
▲ Effect ▲ mailto:effect@msa.biglobe.ne.jp ▲ more△musement ▲  
● http://www2s.biglobe.ne.jp/~effect/index.cgi ● more\<ommunication ●  
▼★★★★▼★★★★★★★★★★★★★★★★★★▼★★★★★★★★★★▼

<a id="rth100w-gnp-txt"></a>

### rth100w/GNP.TXT

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Radius Theta  /  GNP.TXT  
English reference translation  /  WWGP 2003-7

★★★★★★★★★★★★★★★★★★★★★★★★★★★★★★

	General Name-entry Project for WonderWitch  
"GNP name entry"

					Ver1.00	2002/02/02  
		  (c)2002, Effect(effect@msa.biglobe.ne.jp).

★★★★★★★★★★★★★★★★★★★★★★★★★★★★★★

◆1.What is this?

GNP name input software "GNP name entry" manual.  
WonderSwan Black and White Soft. The mono-slot display is also available in color machines.

◆2.Medium

GNP.TXT Manual  
GNP.FX Name input software (transfer file)  
(Please transfer GNP.FX to /rom0/)

name.gnp GNP name file (name file)  
(made automatically to /ram0/)

◆3. Operation method

First, the list screen will appear.  
Select the name you want to change, and move to the name input screen.

· List screen

X Move Cursor  
A To name input screen  
B End without changing the name  
START Save and ending the name

· Name input screen

X Move Cursor  
Y4-Y2 Move the input position  
Y1-Y3 Changes in character type (Hira → Kata → English)  
A Input characters  
B BackSpace  
START Back to List

To turn off the name, it is easy to hit the B first.  
"Blank" is located on the alphanumeric page.  
"- (sound pull)" is located on the page of the Heian name.

◆4. Name

GNP can register the name of 8 people.

The name for one person is divided into "long name" and "abbreviation".  
"Long name" can be used with hiragana, katakana, alphanumeric characters,  
"Abbreviation" can only be used with alphanumeric characters.  
(e.g., Long Name Effects, Abbreviation "EFC")

◆5. GNP

"GNP" is a project that comprehensiveizes name input.  
Make a name file beforehand,  
GNP compatible software is used.  
There is also a library that can support GNP by yourself.

The latest version of "GNP name entry" "GNP library" is  
http://www2s.biglobe.ne.jp/~effect/index.cgi  
↑ is published.

"GNP name entry" is "freeware".  
"You can use it for free" in the range of goodwill.  
You can download and reprint the remodeling pads. Copyrights are found in Ef.

Also, if you are in bundle with GNP compatible software,  
Set "GNP.TXT" "GNP." FX and be included with the change. \[GNP.FX\]

▲ Effect ▲ mailto:effect@msa.biglobe.ne.jp    ▲ more△musement     ▲  
● http://www2s.biglobe.ne.jp/~effect/index.cgi ● more\<ommunication ●  
▼★★★★▼★★★★★★★★★★★★★★★★★★▼★★★★★★★★★★▼

---

[← WWGP catalogue](../README.md)
