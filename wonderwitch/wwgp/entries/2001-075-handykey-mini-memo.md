# HandyKey & Mini Memo

**WonderWitch Grand Prix 2001, entry No. 75**

Katsuhisa Takahashi

> Connect a miniature input device to the handheld and use it to enter short notes.

*Open · 1 FX · 1 FR*

## Download from Qute (original archive)

- [HandyKey.zip](http://wwgp.qute.co.jp/2001/entry/00075/HandyKey.zip) — Original package · 287.4 KiB

### Individual WonderWitch files (2)

A single FX file may need other resources. The original package keeps the files together.

- [HandyKey/mmemo\_bin/MMemo.fx](http://wwgp.qute.co.jp/2001/entry/00075/HandyKey/mmemo_bin/MMemo.fx) — FX · 12.1 KiB
- [HandyKey/mmemo\_src/memoicon.fr](http://wwgp.qute.co.jp/2001/entry/00075/HandyKey/mmemo_src/memoicon.fr) — Resource · 272 B

### More from Qute (1)

- [HandyKey/readme.html](http://wwgp.qute.co.jp/2001/entry/00075/HandyKey/readme.html) — Original document · 13.3 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| HandyKey.zip | `0fda0c0665de11e2d74a8f7bc5860fb442caefaeaa91895ec4acedaa2b90046c` |
| MMemo.fx | `f8e3d3ab6ea70df7e24a61ec092bdaa7ee8f2458ce38a91a7b4723c665a50582` |
| memoicon.fr | `b9ba3cbb591868d5f9adb641150b69c07f9bb2d9e454997bd115f11490d1b01c` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part B](http://wwgp.qute.co.jp/2001/entry2001b.zip)

## English reading copies

- [HandyKey/readme.html](#handykey-readme-html)

<a id="handykey-readme-html"></a>

### HandyKey/readme.html

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00075/HandyKey/readme.html) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

HandyKey & Mini Memo  
WonderSwan  
Small key input device "HandyKey"  
&  
Special application "Minamemo"  
Concept  
The small key input device directly connected to WonderSwan made to enable text input.  
Key input device "HandyKey" uses one-chip microcomputer (ATMEL AVR), sends the corresponding code to the pressed key to the swan via serial communication.  
The dedicated application "Minimo" is sent to the key code alphanumeric, hiragana, katakana, and symbols to be converted and saved. Although the current version does not support kanji input, it is useful even if it is the purpose of taking a little note on the go.  
How to use  
"HandyKey" starts only by plugging into the WonderSwan communication connector. If you start "Special application" in this state, you can input text.  
The text you entered is saved in the file and you can read the contents even if "HandyKey" is not connected.  
Hardware  
HandyKey is composed of a circuit that connects 4x4 key matrix to the port of AVR One-Chip Microcontroller, and sends the corresponding code to WonderSwan with serial communication. Don’t send anything unless the key is pressed.  
Because the power is taken from the swan communication connector, external power is not required.  
Circuit diagram  
The key code that is sent to the pressed key is as follows.  
Key code  
B0  
B1  
B2  
B3  
B4  
B5  
B6  
B7  
B8  
B9  
BA  
BB  
BC  
BD  
BE  
BF  
firmware  
source file (handykey\_src.zip)  
binary file (handykey\_bin.zip)  
Software  
"HandyKey" dedicated application "Minamemo" is a 14-key character with a few keys, except "confirmation" and "cancel" from 16 keys of HandyKey, to enter the symbol, Uses shifting methods by multiple inputs of the same key.  
Hiragana, when katakana input, by specifying a separate key of romaji vowel and vowel in addition to the shift method, it is considered to be easier to enter.  
The key placement of alpha/hiragana/katakana mode, numeral mode, symbol mode is as follows.  
English/Hurakana/Katakana mode  
U  
I  
A  
Decision  
SP  
E  
KGC  
SZF  
TDJ  
O  
NLQ  
HPB  
MV~  
Cancel  
BS  
YX-  
R?!  
W.,  
Number mode  
7  
8  
9  
SP  
4  
5  
6  
\\  
1  
2  
3  
$  
BS  
0  
@  
\#  
Symbol mode  
=\|  
^~  
"!  
SP  
Decision  
+-  
\*/  
\\$  
@#  
()  
\[\]  
{}  
\<\>  
BS  
Cancel  
;:  
.,  
!?  
If you type " WonderSwan", first press the Y3 button of the swan to switch the input mode to katakana.  
Next press the "W" key, and then press the "A" key to convert it to "W".  
Next, press the "N" key, and then press the "T" key twice, and the display will be \[ND\]. Then press the "A" key and it will be converted to "NDA".  
Next, press the "Y" key three times, and the display will be \[-\]. Press the "Fixed" key in this state and it will be converted to "-".  
Now you can enter the "Wonder". If you mistake the input, you can cancel the "Revoke" key.  
Similarly, press "S""""W"""A and then press "N"""Fixed"N"Fix" and "Switch" will be converted.  
If the undetermined character is not specified, the "defined" key is entered as a space, and the "revocation" key is input as a backspace.  
In "Minimemo" the following functions are assigned to the key of the swan.  
Key Features  
Y1  
Switching/overwrite mode  
Y2  
Edit menu display  
Y3  
Input mode switch  
Y4  
Deleting One Character (DELETE)  
X1  
cursor ↑  
X2  
Cursor→  
X3  
Cursor  
X4  
Cursor  
A  
Next page  
B  
Previous page  
START  
End menu display  
Press Y2 to Edit menu will appear, and you can edit it by line.  
Editing capability  
gyou fukusha  
Copy the current cursor line to the copy buffer  
Attached Line  
Copy buffer content is attached to the current cursor line  
Line Erase  
Clear current cursor lines  
gyousounyuu  
Insert an empty line into the current cursor line.  
The line below the cursor line is shifted one line.  
Deleting Lines  
Remove the current cursor line.  
The line below the cursor line is shifted one line.  
Page Erase  
Clear current page  
Press the START key to see the end menu, save the edit result to the file, or you can choose whether the exit nests to be destroyed.  
The file is made only one ram0.  
source file (mm, 4\_src.zip) \[mmemo\_src.zip\]  
binary file (mm: 2\_bin.zip) \[mmemo\_bin.zip\]  
About the author  
Katsutoshi Takahashi (Takahashi)  
MAIL:tokoya@mars.dti.ne.jp  
Website: www.mars.dti.ne.jp/tokoya

---

[← WWGP catalogue](../README.md)
