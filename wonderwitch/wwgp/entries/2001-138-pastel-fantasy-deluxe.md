# Pastel Fantasy Deluxe

**WonderWitch Grand Prix 2001, entry No. 138**

Kensuke Mamizu

> A puzzle game also identified in the original documentation as PFWWDX.

*Open · 4 FX*


## English patch

![Pastel Fantasy Deluxe, English patch](img/Pastel-Fantasy-Deluxe-World-WonderWitch-Unl.png)

- [Pastel Fantasy Deluxe (WonderWitch) (EN v0.9).bps](../../patches/Pastel%20Fantasy%20Deluxe%20(WonderWitch)%20(EN%20v0.9).bps) for the No-Intro dump `Pastel Fantasy Deluxe (World) (WonderWitch) (Unl).wsc`

How to apply it, what is translated and the known issues: [WonderWitch patches](../../patches/README.md).

## Download from Qute (original archive)

- [pfwwdx.lzh](http://wwgp.qute.co.jp/2001/entry/00138/pfwwdx.lzh) — Original package · 31.6 KiB

### Individual WonderWitch files (4)

A single FX file may need other resources. The original package keeps the files together.

- [pfwwdx/beginner.pfs.fx](http://wwgp.qute.co.jp/2001/entry/00138/pfwwdx/beginner.pfs.fx) — FX · 1.3 KiB
- [pfwwdx/expert.pfs.fx](http://wwgp.qute.co.jp/2001/entry/00138/pfwwdx/expert.pfs.fx) — FX · 956 B
- [pfwwdx/original.pfs.fx](http://wwgp.qute.co.jp/2001/entry/00138/pfwwdx/original.pfs.fx) — FX · 2.0 KiB
- [pfwwdx/pfwwdx.fx](http://wwgp.qute.co.jp/2001/entry/00138/pfwwdx/pfwwdx.fx) — FX · 23.9 KiB

### More from Qute (1)

- [pfwwdx/readme.txt](http://wwgp.qute.co.jp/2001/entry/00138/pfwwdx/readme.txt) — Original document · 6.2 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| pfwwdx.lzh | `112a8d2f08901733a8db128d109eab3d25fdff61e4e60519b9e0275cf158e2c2` |
| beginner.pfs.fx | `1af592b0ba55b7fc53b447b1691f3cfbf35aeb135aa0b979069eafb97e3d8676` |
| expert.pfs.fx | `16452c214cd71ae65cd7f03d10eb0c17c4c94b33dfb72ff4b4540215653e14d6` |
| original.pfs.fx | `61af036f585d9f03d057f029d3154cc08bf8eb36cfc6fcd3542768bde2f3cf65` |
| pfwwdx.fx | `4030221f54669a9ca5c1a229892c27ac20f99e9627ff21117ccfee19d85af169` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part C](http://wwgp.qute.co.jp/2001/entry2001c.zip)

## English reading copies

- [pfwwdx/readme.txt](#pfwwdx-readme-txt)

<a id="pfwwdx-readme-txt"></a>

### pfwwdx/readme.txt

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00138/pfwwdx/readme.txt) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Pastel Fantasy Deluxe  /  readme.txt  
English reference translation  /  WWGP 2001-138

///\<TXT\> readme.txt /////////////////////////\[Pastel FantasyWW DX\]///  
Pastel Fantasy Deluxe  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;for WonderWitch  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Version 1.00  
"Operation Manual"  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Copyright(C) K.Shimizu 2001  
/////////////////////////////////////////////////////////////////////

•0." Contents "=======================================================

•1. Introduction  
◆1-1. \<Overview\>  
◆1-2.\<Operating environment\>  
◆1-3.\<Development Environment\>  
•2. How to start  
◆2-1.\<Startup\>  
◆2-2.\<File configuration\>  
•3. Operation method  
◆3-1.\<Operation\>  
◆3-2.\<Title screen\>  
◆3-3.\<How to cancel a character\>  
◆3-4.\<Stage data\>  
•4. Note  
◆4-1.\< About the Disclaimer\>  
◆4-2.\<Support\>  
•5. Version Up History

•1. Introduction "==== === = == == = = ===

◆1-1.\<Outline\>----

▼Pastel Fantage Deluxe (PFWWDX) is a puzzle game.  
Features are:

□1 Stage data is read from external files.  
You can also make your own stage.

□2 Supports both color and mono-sintering machines.

□3 Stage data is prepared according to difficulty level.

□4 You can choose the stage anytime you play.

□5 BGM · Sound effect.

◆1-2.\<Operating environment\>----

▼PFWWDX works in WonderWitch environment.  
16 colors in color, 4 colors in black and white on mono-series.  
SoundIL also sounds BGM and sound effects if it is in /rom0.

◆1-3.\<Development Environment\>---- sampling

▼Developed in the following environment.

•PC...... NEC PC-9821 Cb10/T \[Revision\] (CPU: K-400MHz, RAM: 48MB)  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Windows95 4.00.950 + IE 4.0

• Language...... LSI C-86 for WonderWitch

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;◎WonderWitch ...... FreyaOS 1.1.0  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;FrayaBIOS 1.0.0  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Ged shell 0.81

•Tools...... Text Manager for Win32 Version 0.00  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;D-Pixed version 2.15

•2." kidouhouhou "===================================================

◆2-1.\<Startup\>----

▼ Transfer the following files to WonderSwan,  
Run "Pastel Fantage DX".

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;pfwwdx.fx  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;beginner.pfs.fx  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;expert.pfs.fx  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;original.pfs.fx

\*When running, press Y1 button,  
The color machine is also displayed in black and white.

◆2-2.\<File configuration\>----

▼PFWWDX is composed of the following files.

pfwwdx.fx......... program body (transfer format)  
beginner.pfs.fx...... Stage data for beginners (transfer format)  
Expert.pfs.fx......... Advanced Stage Data (Transmission Format)  
Original.pfs.fx...... Stage data of the previous work (transfer format)  
readme.txt......... Operation manual (read document)  
src.lzh....

•3." Controls "===================================================

◆3-1.\<Operation\>----

□1 X1~4 keys......... cursor move  
□2 A button......... check the decision/character  
□3 B button......... Clear cancel/character  
□4 START key......... Back to title  
□5 Y4 · Y2 button...... Stage selection  
□6 Y3 button......... Trying to do the current stage

◆3-2.\<Title screen\>----

▼When you start, the title screen will be displayed.  
Select GAME START and select the stage data.

◆3-3.\<How to turn off the character\>-------

▼How to turn off the character.

First, hover the cursor over the screen character and click the A button.  
Press. The frame is attached.  
It is a check state. You can check any number at once.  
Then, press the B button.  
In this case, check the character to either upper or lower  
If you have the same color character, the checked character is  
disappear. For example, the same color is aligned,  
When both are checked, with the B value,  
2 disappears. If one is checked,  
Only one disappears.

If you turn off all characters on the screen,  
Stage Clear. Let’s go to next stage!

◆3-4.\<Stage data\> : Beginner : 3

▼Describes stage data.

Stage data is prepared as a text file.  
First, describe the number of stages in the data file.  
Next, describe the placement of the character of the stage.  
8 lines of 12 numbers are arranged in one line,  
Please write only the number of stages.  
Also, the comment line starting with "#" is ignored.  
Please use ".pfs" to find the file extension.

Please refer to the attached stage data when creating.

•4." Caution "=======================================================

◆4-1.\< Copyright · Disclaimer\>- YAMAHA

PFWWDX contains program, data, and document.  
The developer belongs to Shinsui Kensuke.  
Copyright © kyodoryori-story, Ltd. All rights reserved  
You may do any other acts.

▼If damage is caused as a result of using PFWWDX,  
Developers, or any person involved in it, are not responsible.

◆4-2.\<Support\> : : YAMAHA YAMAHA

▼Support on the following website  
Please send your inquiry by e-mail.  
(Please enter the address with the upper case)

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;URL: http://www.geocities.co.jp/SiliconValley/3446/  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;E-mail: k\_shimizu@geocities.co.jp

\*Note that the address may be changed,  
Please note.

•5." baajon'appu rireki "=======================================

&nbsp;&nbsp;□Ver.0.00 (2001/1/31)  
First edition. Published. Submitted to WWGP2001.  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;\<2001/1/31 Wed 11:27PM\>  
///\[EOF\] readme.txt /////////////////////////////////////////////////

---

[← WWGP catalogue](../README.md)
