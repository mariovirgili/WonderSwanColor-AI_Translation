# pianica - melodion

**WonderWitch Grand Prix 2001, entry No. 117**

Seiji Kikuchi

> Use the on-screen keyboard to play notes on a melodica.

*Open · 4 FX*



## English patch

![Melodion, English patch](img/Melodion-World-WonderWitch-Program-Unl.png)

- [Melodion (WonderWitch) (EN v0.9).bps](../../patches/Melodion%20(WonderWitch)%20(EN%20v0.9).bps) for the No-Intro dump `Melodion (World) (WonderWitch) (Program) (Unl).wsc`

![Pianica, English patch](img/Pianica-World-WonderWitch-Program-Unl.png)

- [Pianica (WonderWitch) (EN v0.9).bps](../../patches/Pianica%20(WonderWitch)%20(EN%20v0.9).bps) for the No-Intro dump `Pianica (World) (WonderWitch) (Program) (Unl).wsc`

How to apply it, what is translated and the known issues: [WonderWitch patches](../../patches/README.md).

## Download from Qute (original archive)

- [pia\_mel.lzh](http://wwgp.qute.co.jp/2001/entry/00117/pia_mel.lzh) — Original package · 27.3 KiB

### Individual WonderWitch files (4)

A single FX file may need other resources. The original package keeps the files together.

- [pia\_mel/kaeru.phr.fx](http://wwgp.qute.co.jp/2001/entry/00117/pia_mel/kaeru.phr.fx) — FX · 640 B
- [pia\_mel/kaeru.sco.fx](http://wwgp.qute.co.jp/2001/entry/00117/pia_mel/kaeru.sco.fx) — FX · 768 B
- [pia\_mel/melodion.fx](http://wwgp.qute.co.jp/2001/entry/00117/pia_mel/melodion.fx) — FX · 23.2 KiB
- [pia\_mel/pianica.fx](http://wwgp.qute.co.jp/2001/entry/00117/pia_mel/pianica.fx) — FX · 24.5 KiB

### More from Qute (1)

- [pia\_mel/README.txt](http://wwgp.qute.co.jp/2001/entry/00117/pia_mel/README.txt) — Original document · 5.2 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| pia\_mel.lzh | `e1f0ba3261d3dca270edeaebe2fb1ce4f3f18b3c03cd39af0322352943aa2b94` |
| kaeru.phr.fx | `d230f5684c927f514d5a291cfffd49c668fd68fd89f2bed6280651296647b9bf` |
| kaeru.sco.fx | `cd542110eb213b0998d809c063e9d44f8429a7ca04e9fc3c3097d7bc94a0a030` |
| melodion.fx | `c1e4ac71612a3c636932c4392151cc4ea0823a5451c909779f0661ef4a42696e` |
| pianica.fx | `4f44ce994f6b2a28ae2636e84f9004a3879a09a914a35ebda34ff2482a065e3a` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part C](http://wwgp.qute.co.jp/2001/entry2001c.zip)

## English reading copies

- [pia\_mel/README.txt](#pia-mel-readme-txt)

<a id="pia-mel-readme-txt"></a>

### pia\_mel/README.txt

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00117/pia_mel/README.txt) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

pianica - melodion  /  README.txt  
English reference translation  /  WWGP 2001-117

\-------------------------------------------------------------  
	pianica - melodion  
\-------------------------------------------------------------

•System requirements  
WonderSwan Color,,.  
soundIL is required.

•Overview

Simple music tool.

Hit the music score data (number to tenth section) of a single sound,  
Create a small unit. (This unit is called "phrases". )

After creating some phrases, make them in series  
By aligning, form a series of music.  
Each phrase is set to the attributes of tempo, tone and volume  
dekima su  .  
Designate a phrase for three channels, and make a single music  
Configure. (This unit is called "score". )

You can save the generated music in MML format.

This software is composed of two editors.  
"pianica"----the phrase editor.  
"melodion"---the score editor.

•How to use

pianica.fx and, transfer melodion.fx to WonderSwan and run it.

♪pianica:  
Edit phrases

.Controls  
START :Open menu window  
X1~X4 : Move the cursor up and down  
&nbsp;&nbsp;&nbsp;&nbsp;	Y1	:BackSpace  
Y2 :Play music, stop by pushing again during playback  
Y3 :Overwrite(ovw), Inss mode switch  
Y4 : Switching the field of edits, press and tempo, tone

(on the keyboard)  
A :Enter the corresponding sound level for the keyboard.  
Press and hold the sound length window to open, and you can select it with X button.  
A button is released.  
B :Tap the corresponding sound level to the keyboard. Input is not done.

(on the edit field)  
A : Press and hold, the sound length specified window will open.  
Select the X button and release the A button to change the data.  
B : Press and hold, the keyboard window will open.  
Select the X button and release the B button to change the data.

(on the tempo, on the designated field)  
X1,3 :Toggling tone and tempo  
X2,4 : Data increase/decrease  
A,B :Confirmation of sound

.Musical note  
You can enter up to 60 notes in one phrase.  
1 note is composed of a scale and a length.

The sound level is normally, but the length of the note is 1 for 4 minutes.  
The number with the bar on the head is the length of the number (1/digit), and the + mark is the  
1.5 times longer.  
For example, 4 will be the length of the notes, 2 with a bar will be 8 minutes note.  
The numbers attached on the sound floor represent the Octave.

Other notes  
"R"(REST) :Rest  
"~" :Tie  
(Square) :Portamento  
(Return mark) :Revision (not directly affecting music playback)

.Composition  
2/3 of the upper part of the screen  
Edit field. Edit the data of the phrase.

Editing Field  
total : Displays the length of the entire data being edited.  
The right half is 1/48 units.  
(Mid-to-Right): Current editing mode  
(Right side) :Current cursor position/Data count/Max data count(60)

Bottom left  
tone :Current sound color  
tempo :Current Tempo  
length :Current Sound Length  
oct. :Current Octave

.About files  
You can save the phrase from the menu screen.  
Each file has four storage areas, and is a unit of room.  
manages. When saving and reading, filename and room number  
Please select  
(This is the specification to save the number of files generated in the work area...)  
If you specify and save an existing file, overwrite data without checking  
Please note that it will be

♪melodion:  
Edit score.

.Controls  
START :Open menu window  
X1~X4 : Move the cursor up and down  
Y2 :Play music, press again and stop while playing  
A :Enter data in the current cursor block

.Block (solid piece of material)  
The score is composed of 16 oz channel blocks.  
3 types of blocks can be set.  
"phrase": Set the phrase.  
"rest" : Set a fixed time pause state.  
"space" :Enter blank.

Basically, by aligning the phrase from left to the block,  
Configures. Rest is used to make a soundless part of a certain time.  
Blank part is ignored.

You can set the volume and the color of the phrase. For channel 0  
You can also specify tempo. (The entire tempo is based on channel 0. )  
The phrase file also has tempo and sound color information, but in score editing  
This setting is priority.  
Turn the cursor to the block you want to set, and press A to window will  
Open. Set the attribute and select it by the (High) button.

The horizontal flow is independent of each channel, and there is no Sync connection in the vertical series.  
Even if the channel 0 index 0 is 16,  
Channel 1 migrates to index 1 without waiting for 0 progress.

.About files  
You can save the score from the menu screen.  
The file name of the phrase, the sheet music data  
The file is not saved. If you delete the file of the link phrase,  
Please note that it will not be possible to open the score.

&nbsp;&nbsp;&nbsp;&nbsp;.MML  
You can generate MML by choosing "make-mml" from the menu.

\----------------------------------------------------------------------

•Concept  
Mobile Music Tool.  
The music recording device can be used comfortably on the go.

•Highlights

The unit of the production time is fine, so use the time of the frame break  
You can play a little music.

The mono-series can operate continuously for 30 hours or more with a battery.

•About the author  
kikuchi Seiji (fwnb2, 4@mb.infoweb.ne.jp) \[fwnb2897@mb.infoweb.ne.jp\]

---

[← WWGP catalogue](../README.md)
