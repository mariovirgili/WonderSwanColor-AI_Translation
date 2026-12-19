# Yuuki! Paint

**WonderWitch Grand Prix 2001, entry No. 98**

Yuuki Yonezawa (Yuuki!)

> Launch into paint mode and use the handheld as a drawing surface.

*Open · 1 FX*


## English patch

![Yuuki Paint (v1.01), English patch](img/Yuuki-Paint-World-v1-01-WonderWitch-WWGP2001-Unl.png)

- [Yuuki Paint (v1.01) (WonderWitch) (EN v0.9).bps](../../patches/Yuuki%20Paint%20(v1.01)%20(WonderWitch)%20(EN%20v0.9).bps) for the No-Intro dump `Yuuki Paint (World) (v1.01) (WonderWitch) (WWGP2001) (Unl).wsc`

![Yuuki Paint (v1.20), English patch](img/Yuuki-Paint-World-v1-20-WonderWitch-Unl.png)

- [Yuuki Paint (v1.20) (WonderWitch) (EN v0.9).bps](../../patches/Yuuki%20Paint%20(v1.20)%20(WonderWitch)%20(EN%20v0.9).bps) for the No-Intro dump `Yuuki Paint (World) (v1.20) (WonderWitch) (Unl).wsc`

How to apply it, what is translated and the known issues: [WonderWitch patches](../../patches/README.md).

## Download from Qute (original archive)

- [YukPaint.LZH](http://wwgp.qute.co.jp/2001/entry/00098/YukPaint.LZH) — Original package · 25.3 KiB

### Individual WonderWitch files (1)

A single FX file may need other resources. The original package keeps the files together.

- [YukPaint/YukPaint.fx](http://wwgp.qute.co.jp/2001/entry/00098/YukPaint/YukPaint.fx) — FX · 26.9 KiB

### More from Qute (1)

- [YukPaint/ReadMe.htm](http://wwgp.qute.co.jp/2001/entry/00098/YukPaint/ReadMe.htm) — Original document · 8.8 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| YukPaint.LZH | `738cf626d8c4bd5bd2519a192a107172301aebb0083b5b4a7de04b98135f25a9` |
| YukPaint.fx | `23237522e22126de52305a00a6d14372813bfac14339931e7e3945146b7bf3ff` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part B](http://wwgp.qute.co.jp/2001/entry2001b.zip)

## English reading copies

- [YukPaint/ReadMe.htm](#yukpaint-readme-htm)

<a id="yukpaint-readme-htm"></a>

### YukPaint/ReadMe.htm

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00098/YukPaint/ReadMe.htm) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Yuuki! Paint for Wonder Witch  
Yuuki! Paint  
for Wonder Witch  
Version 1.01 (2001/1) WWGP2001 Application  
Copyright (C) 2001 Yuuki!  
Yuuki! Paint for WW  
· WonderSwan Color  
+ WonderWitch is a 241 color dot-painting tool.  
· While it is an editor that runs on the actual machine, it has enough performance to be required when you draw a dot with a multifunctionality. You will be able to use it at a practical level.  
It is the most attractive that you can hit the dots easily and securely anywhere.  
· You can change the pallet for each character. This way, you can use up to 241 colors.  
· Besides the original format, you can save it in a resource format, and you can also save it in the palette.  
· Edit size is 128x128 dots (16x16 characters).  
▼Operating environment and transfer method  
WonderSwan Color  
+ WonderWitch  
mono-n-machines.  
Please transfer YukPaint.fx to TransMagic.  
You can run it from the shell.  
Save image file, load, and work area (SRAM).  
Please make a free area of 9KB or more in the work area.  
▼Controls  
When you run program, the paint mode screen will appear after the title display.  
\*Paint mode  
▼Screen  
\[EDIT Window\] Left  
graphics will be displayed 8 times larger.  
Edit the dot on this screen.  
\[VIEW Window\] upper right of the screen  
The actual size of the image will be displayed.  
\[Pallet\] Right-bottom  
The currently selected palette, the color of the selected palette will be displayed.  
▼Controls  
\[X\] : Move the cursor.  
\[A\] : Draw a dot.  
\[B\] : Syringe. Select the color of the dot in the cursor position.  
\[Y2\],\[Y4\] : Change color.  
\[Y1\],\[Y3\] : Change the palette.  
\[START\] : Display menu. (See below)  
Paint mode screen  
\*Palette Editing  
\[X1\], \[X3\] select RGB, \[X2\]\[X4\] change the value.  
The Y button is the same as the paint mode.  
\[B\] Move to Paint Mode with Key, Menu in \[START\]  
\*Preview mode (PREVIEW MODE)  
The entire image is displayed.  
\[B\] Move to Paint Mode with Key, Menu in \[START\]  
\*Menu  
\[X1\], \[X3\], \[A\], \[B\] or \[START\]  
For files, we explain in detail in "About File Format".  
\[PAINT MODE\] : Move to Paint Mode  
\[PALETTE EDIT\] : Move to Palette Editing  
\[PREVIEW MODE\] : Move to Preview Mode  
\--------------  
\[CHAR COPY\] : Copy the current cursor character  
\[CHAR PASTE\] : paste to the current cursor  
\[PAL SET ALL\] : Change all characters to the currently selected palette.  
\[ROTATE ALL\] : Rotate the entire image, right or left 90 degrees  
\--------------  
\[FILE\] : Save the file, load it  
\[LOAD\] : Load your own format file  
\[SAVE\] : Overwrite to your own format file save  
(overwrite to the last loaded file)  
\[SAVE AS\] : Name your own format file and save it  
\[NEW\] : Clear current image and edit it again  
\----------  
\[PALETTE LOAD\] : Load the pallet  
\[PALETTE SAVE\] : Save the palette  
Maince Load: Load Resource Format File  
\[Save\]: Save to Resource Format File  
\--------------  
\[EXIT\] : Exit and return to the shell  
Menu  
File menu  
File Format  
Original file (ypi):  
With 128x128 dots, save all information.  
Formats can be found in "▼ format of your own format file".  
resource file  (fr):  
The loading can only be used in 16-color packt format, and can be read up to 8x8~128x128 dots.  
save is fixed to 128x128 dots, and supports 16 colors and 4 colors.  
save, the pallet at the loading time is, which is currently selected on the pallet.  
Palette File (ypa):  
Save all 16 pallets.  
When loading, you can choose whether to load all pallets or to load the pallets.  
▼ Format of original format file  
16 colors are stored in a similar form to the Pakto format.  
offset  
+ 0x0000 res\_image\_t (16 bytes)  
+ 0x0010 pallet table (16 colors x16 pallets, 512 bytes)  
+ 0x0210 Image Data  
+ (0x0210+ image data size) Pallet Map Table  
res\_image\_t:  
header magic, type, 'YU'(0x5559), 'PI'(0X4950).  
Other than that, the same as the image resource.  
Pallet Table:  
The pallet is stored in 16 colors x 16 pallets in WORD.  
Image Data:  
16 color ppt format and familiar image data continue.  
Pallet Map Table:  
The palette map of the character is recorded with the height\*width value and BYTE value.  
▼ chosakuken nado  
· The copyright of this software is owned by Yuuki Yonezawa (Yuuki!).  
· The result of using this software, even if any inconvenience or inconvenience occurs, the author and its parties shall not be held responsible.  
· Even if the bugs etc. are found in this software, the author shall not be responsible for the version up.  
▼Afterword  
I am sorry that the document is hard to read. Please be inconvenient because it is instant(^^;  
I think it was a tool that can bear for practical use.  
I would like to upgrade to more version.  
We are planning to open the Witch page on our website, so please check it out.  
Witch is more exciting.  
well, ...  .  
Yuuki!  
Homepage:  
http://i.am/yuukiex/ or  
http://page.freett.com/yuukiex/  
e-mail:  
yuuki-y@pop07.odn.ne.jp

---

[← WWGP catalogue](../README.md)
