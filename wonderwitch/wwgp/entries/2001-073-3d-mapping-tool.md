# 3D MAPPING TOOL

**WonderWitch Grand Prix 2001, entry No. 73**

Bonz

> Place objects to build a three-dimensional map.

*Open · 2 FX*

## Download from Qute (original archive)

- [mapping.zip](http://wwgp.qute.co.jp/2001/entry/00073/mapping.zip) — Original package · 64.5 KiB

### Individual WonderWitch files (2)

A single FX file may need other resources. The original package keeps the files together.

- [mapping/mapping.fx](http://wwgp.qute.co.jp/2001/entry/00073/mapping/mapping.fx) — FX · 34.6 KiB
- [mapping/src/mapping.fx](http://wwgp.qute.co.jp/2001/entry/00073/mapping/src/mapping.fx) — FX · 34.6 KiB

### More from Qute (1)

- [mapping/readme.txt](http://wwgp.qute.co.jp/2001/entry/00073/mapping/readme.txt) — Original document · 3.6 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| mapping.zip | `52579d04429f835d8ebf92f6e32dc89e4fc080fd07513e5689c1aaabd4e8a424` |
| mapping.fx | `c83be5a71e1b42f7b80dbafd10967a6ce870aaba1cac007a708dae66999c62b6` |
| mapping.fx | `c83be5a71e1b42f7b80dbafd10967a6ce870aaba1cac007a708dae66999c62b6` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part B](http://wwgp.qute.co.jp/2001/entry2001b.zip)

## English reading copies

- [mapping/readme.txt](#mapping-readme-txt)
- [mapping/src/readme.txt](#mapping-src-readme-txt)

<a id="mapping-readme-txt"></a>

### mapping/readme.txt

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00073/mapping/readme.txt) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

3D MAPPING TOOL  /  readme.txt  
English reference translation  /  WWGP 2001-73

\============================================================  
&nbsp;&nbsp;&nbsp;&nbsp;3D MAPPING TOOL ver 1.10  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Copyright (C) 2000 - 2001 by Bonz  
\============================================================  
• 3D Printing Tool  
Classical 3D dungeon map can be specified, which will be an alternative to ophthalmic paper.  
You can easily map DOS games and home games with WonderSwan’s switch.  
You can output BMP files, so you can publish the map you created on the homepage etc.

•How to use  
Transfer mapping.fx to rom0.

•Functional overview  
The screen is mainly divided into "main map" "Floor palette" "Wall palette",  
"Main Map Mode" when each screen is active  
"Floor palette mode"" Wall palette mode".  
and, floor, what you choose from the wall palette, to the main map  
Create new features by arrange them.

•Controls  
Y1 :Floor palette→Main map  
Y2 :Main Map→Wall Palette Transfer  
Y3 :Main Map→Floor Palette Move  
Y4 :Wall Palette→Main Map Move  
Open and close the system menu when main map  
X1~X4 : cursor  
A :Decide. Get from the palette. Place it to the main map.  
B :Cancel. Delete  
START : Switch title screen · option screen.  
Screen scrolling with START+X1~X4 when main map  
Other : Wall palette mode, Y1.Y2 vertical and horizontal switch.

• Optional Settings  
From the title screen, you can set the options with the START button.  
The configuration file is created "map.ini" to ram0.

· Map Size X: Size of map X axis. 1~20 (default 16)  
· Map Size Y: size of map Y axis. 1~20 (default 16)  
· Num Origin: Position of coordinates (0,0). Le-Dw (default), Le-Up (top left), Ri-Dw(bottom right), Ri - Up (top right)  
· Bmp Output: BMP file output method. SRAM (default), XMODEM

• System menu window  
When "Main Map Mode" is set, menu window will open with Y4 button.

· New :Clear current edited maps.  
· Wall Rvs : Inverts the map thumbnail. If there is a door etc, it will not flip.  
· Save :Save map data. Select bank 00~09.  
· Load :Load map data. Choose a bank of 00~09.  
· Bmp Out : Output BMP file data with an optional set method.  
· About :"3D Printing Tool"  
· Quit :"3D Printing Tool" is finished.

• save · load  
save, Load Bank 00~09,  
Each file is supported by the save file map00.dat~map09.dat.

• Bitmap output  
The "Bmp Out" command will output the BMP file from the menu.  
From the file for WonderWitch to the file for Windows, you need to convert.

1.If you choose SRAM, exit "3D, 4PING TOOL", and transfer bmpout.fx from ram0 to PC.  
If you selected XMODEM, after determining "Bmp Out", you will receive it with the terminal software.  
2.WonderWitch tool mkfent.exe from command line  
mkfent -r executes with bmpout.fx.  
3.bmpout.bin is created, so convert the file to bmp.

•Important notes  
· The "Save"""Bmp Out(SRAM) command will be forced to overwrite.

•Other information  
The bitmap output function of this software,  
WakuWaku's BMPSaver ver2.01 is used.  
&nbsp;&nbsp;&nbsp;&nbsp;http://www.lares.dti.ne.jp/~hat/soft/wonderwitch/

\============================================================  
negotiable  
&nbsp;&nbsp;&nbsp;&nbsp;http://www2s.biglobe.ne.jp/~tok/bonz/  
&nbsp;&nbsp;&nbsp;&nbsp;bonz125@hotmail.com  
\============================================================

<a id="mapping-src-readme-txt"></a>

### mapping/src/readme.txt

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

3D MAPPING TOOL  /  readme.txt  
English reference translation  /  WWGP 2001-73

\============================================================  
&nbsp;&nbsp;&nbsp;&nbsp;3D MAPPING TOOL ver 1.10  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Copyright (C) 2000 - 2001 by Bonz  
\============================================================  
• 3D Printing Tool  
Classical 3D dungeon map can be specified, which will be an alternative to ophthalmic paper.  
You can easily map DOS games and home games with WonderSwan’s switch.  
You can output BMP files, so you can publish the map you created on the homepage etc.

•How to use  
Transfer mapping.fx to rom0.

•Functional overview  
The screen is mainly divided into "main map" "Floor palette" "Wall palette",  
"Main Map Mode" when each screen is active  
"Floor palette mode"" Wall palette mode".  
and, floor, what you choose from the wall palette, to the main map  
Create new features by arrange them.

•Controls  
Y1 :Floor palette→Main map  
Y2 :Main Map→Wall Palette Transfer  
Y3 :Main Map→Floor Palette Move  
Y4 :Wall Palette→Main Map Move  
Open and close the system menu when main map  
X1~X4 : cursor  
A :Decide. Get from the palette. Place it to the main map.  
B :Cancel. Delete  
START : Switch title screen · option screen.  
Screen scrolling with START+X1~X4 when main map  
Other : Wall palette mode, Y1.Y2 vertical and horizontal switch.

• Optional Settings  
From the title screen, you can set the options with the START button.  
The configuration file is created "map.ini" to ram0.

· Map Size X: Size of map X axis. 1~20 (default 16)  
· Map Size Y: size of map Y axis. 1~20 (default 16)  
· Num Origin: Position of coordinates (0,0). Le-Dw (default), Le-Up (top left), Ri-Dw(bottom right), Ri - Up (top right)  
· Bmp Output: BMP file output method. SRAM (default), XMODEM

• System menu window  
When "Main Map Mode" is set, menu window will open with Y4 button.

· New :Clear current edited maps.  
· Wall Rvs : Inverts the map thumbnail. If there is a door etc, it will not flip.  
· Save :Save map data. Select bank 00~09.  
· Load :Load map data. Choose a bank of 00~09.  
· Bmp Out : Output BMP file data with an optional set method.  
· About :"3D Printing Tool"  
· Quit :"3D Printing Tool" is finished.

• save · load  
save, Load Bank 00~09,  
Each file is supported by the save file map00.dat~map09.dat.

• Bitmap output  
The "Bmp Out" command will output the BMP file from the menu.  
From the file for WonderWitch to the file for Windows, you need to convert.

1.If you choose SRAM, exit "3D, 4PING TOOL", and transfer bmpout.fx from ram0 to PC.  
If you selected XMODEM, after determining "Bmp Out", you will receive it with the terminal software.  
2.WonderWitch tool mkfent.exe from command line  
mkfent -r executes with bmpout.fx.  
3.bmpout.bin is created, so convert the file to bmp.

•Important notes  
· The "Save"""Bmp Out(SRAM) command will be forced to overwrite.

•Other information  
The bitmap output function of this software,  
WakuWaku's BMPSaver ver2.01 is used.  
&nbsp;&nbsp;&nbsp;&nbsp;http://www.lares.dti.ne.jp/~hat/soft/wonderwitch/

\============================================================  
negotiable  
&nbsp;&nbsp;&nbsp;&nbsp;http://www2s.biglobe.ne.jp/~tok/bonz/  
&nbsp;&nbsp;&nbsp;&nbsp;bonz125@hotmail.com  
\============================================================

---

[← WWGP catalogue](../README.md)
