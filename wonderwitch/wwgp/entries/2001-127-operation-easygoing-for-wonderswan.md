# Operation Easygoing for WonderSwan

**WonderWitch Grand Prix 2001, entry No. 127**

Satoto (Tsujigiri no Tsuji software group)

> Complete ten stages to return to the title screen.

*Open · 1 FX*

## Download from Qute (original archive)

- [okiraku.lzh](http://wwgp.qute.co.jp/2001/entry/00127/okiraku.lzh) — Original package · 8.3 KiB

### Individual WonderWitch files (1)

A single FX file may need other resources. The original package keeps the files together.

- [okiraku/okiraku.fx](http://wwgp.qute.co.jp/2001/entry/00127/okiraku/okiraku.fx) — FX · 5.8 KiB

### More from Qute (1)

- [okiraku/README.txt](http://wwgp.qute.co.jp/2001/entry/00127/okiraku/README.txt) — Original document · 3.2 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| okiraku.lzh | `c6f0e3704135df513600f6eb2290c7c060bb90687c1691a2b9350d2c97ae6036` |
| okiraku.fx | `510b0b318e2f46d4a2830bf283b82b3c0c88acdb8b86a7c1f200261ab8264342` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part C](http://wwgp.qute.co.jp/2001/entry2001c.zip)

## English reading copies

- [okiraku/README.txt](#okiraku-readme-txt)

<a id="okiraku-readme-txt"></a>

### okiraku/README.txt

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00127/okiraku/README.txt) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Operation Easygoing for WonderSwan  /  README.txt  
English reference translation  /  WWGP 2001-127

\-------------------------------------------------------------------------------  
\[Title\]  
Operation Easygoing for WonderSwan  
\-------------------------------------------------------------------------------  
\[Maker\]  
Satoto (Tsujigiri no Tsuji software group)  
\-------------------------------------------------------------------------------  
\[System requirements\]  
· WonderSwan  
· WonderSwan Color (screen works with mono)  
\-------------------------------------------------------------------------------  
\[How to use\]  
Transfer the executable file "oki.fx" to the WS body, \[okiraku.fx\]  
Run from the launcher.  
"How to play"  
Use the arrow type button "Segawa" to destroy all "Ojamamaru".  
\[Title screen\]  
· Click the START button button to start the game.  
· Press Y3 to, End the game.  
\[Game screen\]  
· The field is a 12 x 8 mass horizontally with black and white checker pattern.  
· On the right side of the screen, the current number of faces, the rest of the brake, the number of errors per transaction will be displayed.  
· The arrows that are turning on the field are left "serious".  
· The rounded items on the field are "Ojamamaru".  
· Turning "Secret" is, Press A to, move in that direction.  
· "Segawa" can be destroyed by body to "Ojamamaru".  
· The "supple" is moving, press the A button again to stop.  
· When stopping, consume one brake.  
· However, if the brake is 0, it cannot stop.  
· If "segawa" is not open in the field, it becomes a mistake,  
It will be reworked from the beginning of the face.  
· Completed mission to destroy all the Jamma circles. The message is displayed, so  
If you press something, proceed to the next face.  
· Clear all 10 faces, return to the title screen.

\* There is a backing. Look at the source and look for it.  
\-------------------------------------------------------------------------------  
\[About Face Data\]  
If you have cleared all stages, let’s create your own face.  
stage\_data in source file "oki.c" is the data of the face.  
1 line is one-sided data, and 12 bits representing the target are 8 columns,  
x coordinates of the radar, y coordinates, aligned in the order of the number of brakes.  
When changing the total number of faces, change the value of "LAST\_STAGE" macro.

Compile, convert to transfer format is normally supported.  
(Refer to 53~54 pages of the manual. )  
The file is "oki. ''.  
I can only try LSI-C but I should have problems with Turbo C.  
\-------------------------------------------------------------------------------  
\[Copyrights\]  
This software is in the hood.  
This software is distributed, but it is okay to go freely,  
Please note that the contents are not distributed. Please make sure to enjoy them alone.  
\-------------------------------------------------------------------------------  
\[Contact\]  
In the soft-prototype circle "Tsuji-no-Tsuji", we develop various game software  
. Around March 2001, the following URL will be available for the software.  
(I am planning to do it. It is now totally different)  
If you have any comments, comments, etc., including this software, very  
Please feel free to contact us.  
Also, if you make an interesting stage, I would be happy to send it to the author.

Satoto  
	e-mail: gaz@ma4.justnet.ne.jp  
	URL:    http://www4.justnet.ne.jp/~gaz/  
\-------------------------------------------------------------------------------

---

[← WWGP catalogue](../README.md)
