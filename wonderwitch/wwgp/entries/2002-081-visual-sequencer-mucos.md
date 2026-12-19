# Visual Sequencer -MUCOS-

**WonderWitch Grand Prix 2002, entry No. 81**

Kensuke Mamizu · Sequencer

> A visual sequencer for composing music with the built-in sound hardware.

*Tools · 2 FX · 2 IL*



## English patch

![Visual Sequencer MUCOS, English patch](img/Visual-Sequencer-MUCOS-World-Ja-WonderWitch-Program-Unl.png)

- [Visual Sequencer MUCOS (WonderWitch) (EN v0.9).bps](../../patches/Visual%20Sequencer%20MUCOS%20(WonderWitch)%20(EN%20v0.9).bps) for the No-Intro dump `Visual Sequencer MUCOS (World) (Ja) (WonderWitch) (Program) (Unl).wsc`

How to apply it, what is translated and the known issues: [WonderWitch patches](../../patches/README.md).

## Download from Qute (original archive)

- [mucos.lzh](http://wwgp.qute.co.jp/2002/entry/00081/mucos.lzh) — Original package · 52.7 KiB

### Individual WonderWitch files (4)

A single FX file may need other resources. The original package keeps the files together.

- [mucos/\_filesel.il](http://wwgp.qute.co.jp/2002/entry/00081/mucos/_filesel.il) — Library · 6.2 KiB
- [mucos/mucos.fx](http://wwgp.qute.co.jp/2002/entry/00081/mucos/mucos.fx) — FX · 14.2 KiB
- [mucos/sound.il](http://wwgp.qute.co.jp/2002/entry/00081/mucos/sound.il) — Library · 9.1 KiB
- [mucos/src/\_filesel/sample/sample.fx](http://wwgp.qute.co.jp/2002/entry/00081/mucos/src/_filesel/sample/sample.fx) — FX · 1.5 KiB

### More from Qute (1)

- [mucos/readme.txt](http://wwgp.qute.co.jp/2002/entry/00081/mucos/readme.txt) — Original document · 6.3 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| mucos.lzh | `2ec1a369741b24f678d1a524389171fe0f224c6aa95a6cdb708d2ebba392fb2f` |
| \_filesel.il | `bb3b691cfdd0e524a771ef6a6aa4f287f81f264694f3c07c397f9f1400685ca7` |
| mucos.fx | `707dbb0890600a52a8f75ee1147e2b481ec90e20f713f851b9e93e7f90ea396b` |
| sound.il | `aefdc2201b35d2bd280002379e015c1fd8e32d80fa8ff5dc6308b874a0584fda` |
| sample.fx | `b23ee2bc2481470a7cb47345088c5b9bdbf486d942e6dec7278476aa9d644924` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2002/allworks.htm)
- [Collection ZIP · 2002 · Tools](http://wwgp.qute.co.jp/2002/entry/wwgp2002_tool_entry.zip)

## English reading copies

- [mucos/readme.txt](#mucos-readme-txt)
- [mucos/soundil.txt](#mucos-soundil-txt)
- [mucos/src/memo.txt](#mucos-src-memo-txt)

<a id="mucos-readme-txt"></a>

### mucos/readme.txt

[Original on Qute](http://wwgp.qute.co.jp/2002/entry/00081/mucos/readme.txt) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Visual Sequencer -MUCOS-  /  readme.txt  
English reference translation  /  WWGP 2002-81

///\<TXT\> readme.txt ///////////////////////////////////////\[MUCOS\]///  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Visual Sequencer -MUCOS-  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;for WonderWitch  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Version 1.00  
"Operation Manual"  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Shimizu.K 2002  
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
◆3-1.\<Key operation\>  
◆3-2.\<Title screen\>  
◆3-3.\<Edit screen and how to use it\>  
•4. Note  
◆4-1.\< About the Disclaimer\>  
◆4-2.\<Support\>  
•5. Version Up History

•1. Introduction "==== === = == == = = ===

◆1-1.\<Outline\>----

▼Visual Se-Swan -MUCOS- (hereinafter "MUCOS")  
This is a sequencer for creating songs using built-in sound sources.  
Features are:

□1 4 PCM sound source channels with WonderSwan are available.

□2 Visually susceptible piano roll screen.

□2 Supports both color and mono-sintering machines.

□3 Created data to MML file for WonderWitch  
can be converted.

◆1-2.\<Operating environment\>----

MUCOS works in WonderWitch environment.  
4 colors in color machines, 4 colors in monosing machines.  
SoundIL and FileSelIL are included.

\*Please update your OS to the latest version.

◆1-3.\<Development Environment\>---- sampling

▼Developed in the following environment.

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;◎PC ...... EPSONDIRECT EDiCube Note NC820  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(Celeron 800MHz, RAM: 320MB)  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;WindowsMe 4.90.3000

• Language...... Digital Mars C/C++ Compiler 8.26n  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Turbo C 2.01  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;LSI C-86 for WonderWitch

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;◎WonderWitch ...... FreyaOS 1.1.6 beta1  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;FrayaBIOS 1.0.0  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Ged shell 0.81

•Tools...... Text Manager for Win32 Version 0.00  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;D-Pixed version 2.17

•2." kidouhouhou "===================================================

◆2-1.\<Startup\>----

▼ Transfer the following files to WonderSwan,  
Run "MUCOS".

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;mucos.fx  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;soundil.il  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;\_filesel.il

\*When running, press Y1 button,  
The color machine is also displayed in mono-n.

◆2-2.\<File configuration\>----

▼MUCOS is composed of the following files.

mucos.fx.................. program (transfer format)  
soundil.il.......... sound driver (transfer format)  
\_file.il...... File selection library (transfer format) \[\_filesel.il\]  
readme.txt......... Operation manual (read document)  
src/......... source codes

•3." Controls "===================================================

◆3-1.\<Key operation\>---- sampling

□1 X1~4 keys......... cursor move  
...... Channel selection  
□6 Y3 button...... Play the range displayed on the screen  
□2 A button......... Determination/Note addition  
□3 B button......... Cancel/Remove Notes  
□4 START key......... close  
□7 Y1~4 key while holding B button...... scroll screen

◆3-2.\<Title screen\>----

▼When you start, the title screen will be displayed.  
Press the key to move to the edit screen.

◆3-3.\<Edit screen and how to use it\>- : '

□1 Piano Roll

First, the latticed surface in the center is called a piano roll.  
By aligning small parts called "notes" here,  
Create a song. The left side is with a keyboard. The number of the keyboard is  
The position of each Octave c (d).

\# Thinking that it is like a lateral game screen  
\# may be easy to understand (^ ^)

□2 Sound floor display

The upper left is the sound floor display. Here is the sound level of the cursor position  
Display. The sound level that MUCOS can be used is O2 (Octave 2).  
The range of b (s) from c (d) to O11 (octave 11).

□3 Channel display

The channel currently edited is displayed in the upper right and the lower right corner.  
. In MUCOS, WonderSwan’s PCM sound source is 4 channels  
can be used. Also. channel is Y4 and Y2 button  
Select

□4 Menu

There is a menu to operate various operations in the lower left.  
The following items:

• New......... Clear the edits and return to the initial state.  
• Open......... reads the data stored in the file.  
• Save......... Save the contents in the edit file.  
• MML......... Converting the contents of the edit to MML and converting it to a file  
Save.

\* Note that you cannot read converted MML files.  
Save the data you are editing.

•4." Caution "=======================================================

◆4-1.\< Copyright · Disclaimer\>- YAMAHA

▼MUCOS includes program, data, and document copyright,  
The developer belongs to Shinsui Kensuke.  
Copyright © kyodoryori-story, Ltd. All rights reserved  
You may do any other acts.

▼If you suffer damage as a result of using MUCOS,  
Developers, or any person involved in it, are not responsible.

◆4-2.\<Support\> : : YAMAHA YAMAHA

▼Support on the following website  
Please send your inquiry by e-mail.  
(Please enter the address with the upper case)

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;URL: http://www.gcc.ne.jp/%7Emamizu/  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;E-mail: mamizu@gcc.ne.jp

\*Note that the address may be changed,  
Please note.

•5." baajon'appu rireki "=======================================

&nbsp;&nbsp;□Ver.1.00 (2002/5/12)  
First edition. Published. Submitted to WWGP2002.  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;\<2002/5/12 Sun 11:47PM\>  
///\[EOF\] readme.txt /////////////////////////////////////////////////

<a id="mucos-soundil-txt"></a>

### mucos/soundil.txt

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Visual Sequencer -MUCOS-  /  soundil.txt  
English reference translation  /  WWGP 2002-81

\---------------------------------------------------------------------------  
WonderWitch SoundIL Redistribution Notice  (2001.7.18)

	sound.il

Copyright (C)2000,2001 Qute Corporation.  
Original SoundDriver for WonderSwan Version 1.0 Copyright (C)Ikuo Komiyama

This software is the same as the program that uses the software, or  
The same cartridge contains the same solvent, which can be re-distributed.  
This software is not available for rent to third parties.  
against this software, reverse engineering, decompile, reverse asen  
Cannot be bulled.  
This software is unguaranteed and supported.

WonderWitch-Info@qute.co.jp  
\---------------------------------------------------------------------------

<a id="mucos-src-memo-txt"></a>

### mucos/src/memo.txt

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Visual Sequencer -MUCOS-  /  memo.txt  
English reference translation  /  WWGP 2002-81

Sheet Music Data Storage Format

Stored in BYTE type array.  
10(O2~O11)×12(A~G)  
The top bit is 0 for single, 1 for double  
-1. If there is no note

Minimum unit is 16 minutes note.

Maximum length of the sequence is 64 (64 x 16 x 4 channels = 4096byte)

Specify the file to the startup option

---

[← WWGP catalogue](../README.md)
