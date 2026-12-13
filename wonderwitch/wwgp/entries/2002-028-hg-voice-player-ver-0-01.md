# HG-voice-player ver.0.01

**WonderWitch Grand Prix 2002, entry No. 28**

won-wan (Hiroyuki Tsutsumi) · High-quality audio output experiment

> An experimental player for testing higher-quality voice output on the handheld.

*Tools · 1 FX*

## Download from Qute (original archive)

- [hg\_vp.lzh](http://wwgp.qute.co.jp/2002/entry/00028/hg_vp.lzh) — Original package · 154.3 KiB

### Individual WonderWitch files (1)

A single FX file may need other resources. The original package keeps the files together.

- [hg\_vp/bin/hgvp.fx](http://wwgp.qute.co.jp/2002/entry/00028/hg_vp/bin/hgvp.fx) — FX · 3.2 KiB

### More from Qute (1)

- [hg\_vp/doc/README.htm](http://wwgp.qute.co.jp/2002/entry/00028/hg_vp/doc/README.htm) — Original document · 788 B

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| hg\_vp.lzh | `bc6be53a1ea0afddf6e450fd3e9f2c112ee4b9676509295059037e0ff081006e` |
| hgvp.fx | `60b51879d6630c53edeb5a31d52e90be2c74ba6ff645adf6f436cebc3f449a03` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2002/allworks.htm)
- [Collection ZIP · 2002 · Tools](http://wwgp.qute.co.jp/2002/entry/wwgp2002_tool_entry.zip)

## English reading copies

- [hg\_vp/doc/README.htm](#hg-vp-doc-readme-htm)
- [hg\_vp/doc/README2.htm](#hg-vp-doc-readme2-htm)
- [hg\_vp/doc/hgvp.doc.txt](#hg-vp-doc-hgvp-doc-txt)

<a id="hg-vp-doc-readme-htm"></a>

### hg\_vp/doc/README.htm

[Original on Qute](http://wwgp.qute.co.jp/2002/entry/00028/hg_vp/doc/README.htm) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

hg-vp v0.01 \[won-wan\]  
WWGP2002  
Title: voice-player ver...  
Project Genre Test Program  
Features \_ WonderSwan  
(Recommended) Headphone Adapter  
OS-version : FreyaOS 1.1.5  
Usage  
Concept High-quality PCM Regeneration Experiment  
Author :won-wan  
gch07232@nifty.ne.jp  
http://www.wht.mmtr.or.jp/~hirotsu/

<a id="hg-vp-doc-readme2-htm"></a>

### hg\_vp/doc/README2.htm

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

hg-vp v0.01 \[won-wan\]  
How to use  
1. Convert PCM data to hg-vp data format on PC  
riff2ww.exe is only for wav(riff,48kHz,16bit,stereo) file.  
2. Transfer generated 4 data to wonder-witch (/rom0)  
3. When you run the program, loop the pcm data  
Use Headphone Adapter  
4. Playing: there is no screen display especially  
5. Press something key and return to the shell.  
Data format  
The upper left channel, lower, upper right channel, and lower  
filename is data\_lh,data\_ll,data\_rh,data\_  
All 64kB fixed  
Make the original data to the 241 level of the Orientation, and separate it to the upper/lower level by 15.  
This 4bit data and the next 4bit data value is 1byte data.  
(Data sort set to sound\_set\_wave)  
4bit data is 131072 (approx. 2.7sec)  
Samples are included in the classic data.  
I converted the midi data to wav recording (44.1kHz) and it is a little bit speedy.

<a id="hg-vp-doc-hgvp-doc-txt"></a>

### hg\_vp/doc/hgvp.doc.txt

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

HG-voice-player ver.0.01  /  hgvp.doc.txt  
English reference translation  /  WWGP 2002-28

/\*----------------------------------  
&nbsp;&nbsp;hg-vp ver.0.01        2002. 5.10  
&nbsp;&nbsp;(c) won-wan \[ Tsutsumi Hiroyuki\]  
\----------------------------------\*/

Unmodified wonder-swan  
	\< 240 level , 48.0 kHz , stereo \>  
Play sound with the software.  
Now, noise is the same, it is more than normal voice playback.  
Just hard to play, just 2.73sec and too short..  
I'm not in the capacity.

riff2ww.c can be compiled with small-model.  
Dos does not output the lower case file name, so  
Changed the data file name. → hg-vp  
If there were people who had never been at all the previous time, perhaps because of the col.  
I had not checked in dos because I moved in Be last time.

How to use  
First, prepare wav file as the original data.  
Please use the riff2ww of the appendix to create a data file for playback.  
(Note: Only 48.0kHz, 16bit, and stereo RIFF format supported)  
Output size is 64kBx4 fixed.

Then, move and run to play loop.  
Please listen to the headphone terminal.

System requirements  
Supported hardware  
Wonder-Swan, Wonder-Sone Color  
OS version  
No dependencies (not confirmed)

History  
2002. 5. 8 ver.0.00 WWGP2002  
2002. 5.10 ver.0.01 riff2ww can be operated with DOS. Change the data file name

\============================================  
name  :  won-wan(Tsutsumi Hiroyuki)  
e-mail:  gch07232@nifty.ne.jp  
HP    :  http://www.wht.mmtr.or.jp/~hirotsu/  
\============================================

---

[← WWGP catalogue](../README.md)
