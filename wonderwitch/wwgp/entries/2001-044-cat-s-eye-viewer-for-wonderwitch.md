# Cat's Eye Viewer for WonderWitch

**WonderWitch Grand Prix 2001, entry No. 44**

KAKKO

> A viewer that communicates with a companion program on the PC.

*Open · 2 FX · 3 FR*

## Download from Qute (original archive)

- [nekoview.LZH](http://wwgp.qute.co.jp/2001/entry/00044/nekoview.LZH) — Original package · 26.6 KiB

### Individual WonderWitch files (5)

A single FX file may need other resources. The original package keeps the files together.

- [nekoview/nekoview.fx](http://wwgp.qute.co.jp/2001/entry/00044/nekoview/nekoview.fx) — FX · 12.1 KiB
- [nekoview/readme.fx](http://wwgp.qute.co.jp/2001/entry/00044/nekoview/readme.fx) — FX · 768 B
- [nekoview/src/neko\_hed1.fr](http://wwgp.qute.co.jp/2001/entry/00044/nekoview/src/neko_hed1.fr) — Resource · 160 B
- [nekoview/src/neko\_hed2.fr](http://wwgp.qute.co.jp/2001/entry/00044/nekoview/src/neko_hed2.fr) — Resource · 160 B
- [nekoview/src/nekoicon.fr](http://wwgp.qute.co.jp/2001/entry/00044/nekoview/src/nekoicon.fr) — Resource · 272 B

### More from Qute (1)

- [nekoview/README.htm](http://wwgp.qute.co.jp/2001/entry/00044/nekoview/README.htm) — Original document · 5.4 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| nekoview.LZH | `295ca9d7a8f20768c626a95d7d5a59698ace95bf73ea7c4aacb06f77b25d8aee` |
| nekoview.fx | `5ec5343866bda9c7f25a910cf822ba2f9a84248b07910c614a6cdee27fcf8c0f` |
| readme.fx | `36557e7382401910f1aa1454ecf7c7068ff2d218278b80a25d9ac8cef5cf447d` |
| neko\_hed1.fr | `5165b9e0150126f4954ff7391917358dc47aefe9d6f92864024e0907e4c5baba` |
| neko\_hed2.fr | `d81d81549b57b2cb1fca1823dbbe397e125957fa75346e480945582e6ce3d14c` |
| nekoicon.fr | `f8a2aa156df770d31a929f85087a4fbd8200134601dbc0c48c818a42fa86d8de` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part A](http://wwgp.qute.co.jp/2001/entry2001a.zip)

## English reading copies

- [nekoview/README.htm](#nekoview-readme-htm)

<a id="nekoview-readme-htm"></a>

### nekoview/README.htm

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00044/nekoview/README.htm) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Cat's Eye Viewer for WonderWitch  
☆  
(something) fickle Viewer for WonderWitch R2.000  
2001.01.28  
Title  
· Cat's Eye Viewer for WonderWitch  
About the author  
· Author: KAKKO  
· Website: http://homepage2.nifty.com/b-soft/  
How to use  
· A: Select menu item  
· B: menu display  
· X1, X3: Display page move  
· X4,X2: Move menu cursor  
· Click here for detailed instructions.  
System requirements  
· Model: WonderSwan, WonderSwan Color  
· OS:FreyaOS 1.1.0  
· Ged shell 0.81  
Concept  
· It is a software to read text files with WonderSwan.  
· How about as a portable reading terminal?  
· It is also possible to use the cat's eyes to kill time.  
Program  
· nekoview.fx (Please transfer to WonderSwan. )  
Readme (data for display testing)  
· readme.fx ( transfer to WonderSwan along with the program, please use it for display testing. )  
Source files  
· src directory  
★  
How to use  
Meg Launcher Screen  
B button shows the menu, select the launcher ( A button) and make the menu screen of Meg.  
Launching the cat's eye viewer  
Select "cat's eye viewer" on the Meg launcher screen and start ( A button ).  
File selection  
The list of file names is displayed, move the cursor (X1~4 button) and select the file you want to display ( A button ). The file name is displayed in the order of /rom0 directory, /ram0 directory, and /kern directory.  
Controls  
Key operation is as follows.  
X1:Previous X3:Next Page  
A: Running the Select Menu  
B: Display menu  
X2, X4: Move menu cursor  
START: End of the eye viewer of cats  
\[File\]  
When you execute the file menu, it will be the file selection screen as well as when you start. The filename of the first Niconico mark is the file in the /rom0 directory, the static trash mark is in the /ram0 directory, and the big remark indicates the file in /kern file. Select the file name you want to display in the cat's eye viewer. Key operation is as follows.  
X1: Up cursor  
X3: Down the cursor  
X4: File selection screen for the next page  
X2: File selection screen of previous page  
A: Select the file at the cursor position  
B: Unless you select, you can go through the menu.  
\[Trans\]  
Send text files from PC to WonderSwan. In advance, connect WonderSwan with PC with the cable, and start the communication program on the PC side. What is the communication program on the PC? The communication settings are as follows.  
speed: 9600bps  
data: 8bit  
parity: none  
stop bit: 1  
flow control: none  
new-line: send CR/ recv CR+LF  
kanji code: ShiftJIS  
local echo: off  
When you run the command line in the eye viewer of the cat, on the PC side communication program  
% file name ?  
It appears. Enter the file name when saving with WonderSwan. Press the return key and then query the file size as below.  
% file size \[byte\] ?  
Enter the size of the file to be transferred. This value is not strictly necessary, but please enter a larger value than the size of the file to be transferred. If you enter the return key when entering the file name, and size, the communication process will be ending. When you enter the file size,  
% send text data. please.  
and displayed, will wait for data to be transferred. Send text data from the PC communication program. The end of the transfer ends with a line starting with ".". Write a line of "" at the end of the file you want to transfer, or after the text file transfer, please manually enter it from the PC keyboard.  
\*This communication feature is not very stable, so if you have a WonderWitch development environment, you should use TransMagic to transfer text files that you want to transfer with mkfent.  
\[End\]  
Ends the cat’s eye viewer.

---

[← WWGP catalogue](../README.md)
