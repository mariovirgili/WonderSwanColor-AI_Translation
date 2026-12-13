# BMPSaver v2.01 — Screen Capture Library

**WonderWitch Grand Prix 2001, entry No. 152**

Kazuhide Hatsuyama

> A screen capture library for saving WonderSwan graphics as bitmap images.

*Open · 1 FX · 3 FR*

## Download from Qute (original archive)

- [BMPSaverWWGP.zip](http://wwgp.qute.co.jp/2001/entry/00152/BMPSaverWWGP.zip) — Original package · 41.6 KiB

### Individual WonderWitch files (4)

A single FX file may need other resources. The original package keeps the files together.

- [BMPSaverWWGP/sample/bssample.fx](http://wwgp.qute.co.jp/2001/entry/00152/BMPSaverWWGP/sample/bssample.fx) — FX · 13.0 KiB
- [BMPSaverWWGP/sample/img1.fr](http://wwgp.qute.co.jp/2001/entry/00152/BMPSaverWWGP/sample/img1.fr) — Resource · 592 B
- [BMPSaverWWGP/sample/img2.fr](http://wwgp.qute.co.jp/2001/entry/00152/BMPSaverWWGP/sample/img2.fr) — Resource · 592 B
- [BMPSaverWWGP/sample/img3.fr](http://wwgp.qute.co.jp/2001/entry/00152/BMPSaverWWGP/sample/img3.fr) — Resource · 96 B

### More from Qute (1)

- [BMPSaverWWGP/readme.txt](http://wwgp.qute.co.jp/2001/entry/00152/BMPSaverWWGP/readme.txt) — Original document · 5.6 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| BMPSaverWWGP.zip | `5bb1698a8b050661570752ec7cf05b4fca690408c5ee8df5bd7217570e61a626` |
| bssample.fx | `75b6c903c3110d4c872a01d999cf82039992fb2c197c09feea19657399e49c2b` |
| img1.fr | `041b3a8672144f38f1cd7541269403e5c6c0ab60219a703955ec6abfae0acf48` |
| img2.fr | `b03121654ead41e04980c26dabd07836dc98b130a7eb3614bab5389d648c88d8` |
| img3.fr | `17a4365f86b4a6df720a9b7fa2d26fd5958264013d0be6f69202d18db4df851e` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part C](http://wwgp.qute.co.jp/2001/entry2001c.zip)

## English reading copies

- [BMPSaverWWGP/readme.txt](#bmpsaverwwgp-readme-txt)

<a id="bmpsaverwwgp-readme-txt"></a>

### BMPSaverWWGP/readme.txt

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00152/BMPSaverWWGP/readme.txt) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

BMPSaver v2.01 — Screen Capture Library  /  readme.txt  
English reference translation  /  WWGP 2001-152

/\*---------------------------------------------------------------------------  
\* "BMPSaver ver2.01"  
&nbsp;\* bmpsaver.lib (2000/07/19 - 2000/12/26) ver 2.01  
&nbsp;\* Copyright (c) 2000, Kazuhide Hatsuyama, All rights reserved.  
&nbsp;\*   mail    : hat@lares.dti.ne.jp  
&nbsp;\*   HomePage: http://www.lares.dti.ne.jp/~hat/  
&nbsp;\*---------------------------------------------------------------------------\*/

□ history

This is a library to save WonderSwan screen in BMP file format.  
By incorporating it into your own program, you can create an introduction image when publishing your work.  
can be done.  
/ram0 or XMODEM communication outputs the screen as a file in BMP format.  
Color is also available.

\----------------------------------------------------------------------

□ File Configuration

readme\_lib.txt : Description File  
bmpsaver.lib : Library body  
bmpsaver.h : Header File  
src/ : source file group  
sample/ : Sample program using BMPSaver

\----------------------------------------------------------------------

□ Function

void bs\_set\_target(int target);  
\---- Target Orientation  
Argument KH\_BS\_SCREEN1, KH\_bs\_SCREEN2, KH \_ BS\_SPRITE Logic  
KH\_BS\_SCREEN1

void bs\_sprite\_set\_range(int start, int count);  
\---- sprite range table  
Like sprite\_set\_range() in BIOS.

void bs\_save\_screen(const char far \*fn, int x, int y, int w, int h);  
\---- File name, coordinates left-top of the area, and save images to /ram0 by specifying the size  
void bsc\_save\_screen(const char far \*fn, int x, int y, int w, int h);  
\---- Color Corres  
void bs\_save\_screen\_xmodem(const char far \*fn, int x, int y, int w, int h);  
\---- XMODEM version  
void bsc\_save\_screen\_xmodem(const char far \*fn, int x, int y, int w, int h);  
\---- Color-enabled, XMODEM version

\----------------------------------------------------------------------

□ Usage

\===== === if you want to save to black and white ram0 === =

(1) bmpsaver.lib in the folder where WonderWitch is installed  
lib\\ folder. (default c:\\Witch\\lib\\)

Then, you can use the source code of the program to import the image.

(2) include bmpsaver.h file.  
(bmpsaver.h is c:\\WWitch\\include\\)

\#include "bmpsaver.h"

(3) Specify the target of import by bs\_set\_target() function. Optional.

bs\_set\_target(int target);  
target is specified as the following logical sum.  
KH\_BS\_SCREEN1 : Screen1  
KH\_BS\_SCREEN2 : Screen 2  
: sprite

(4) When using sprite, bs\_sprite\_set\_range() function  
Specify the range of sprite numbers to be imported.  
This should be the same number as the sprite\_set\_range() function of screen control ss.  
The more sprites are, the more time it takes to complete the import.

bs\_sprite\_set\_range(int start, int count);

(5) In the source code, call the bs\_save\_screen() function in the scene you want to capture the screen.

bs\_save\_screen("filename", x, y, w, h);  
filename: free filename  
x, y: The upper left coordinate of the rectangle area (x\[0,255\], y\[0,250\])  
w, h: Size of the rectangular area (x\[1,256\], y\[1,256)

(6) Compile.  
In this case, add the -l option to lcc86 and link bmpsaver.lib.

Example: lcc86 -o foo.bin foo.obj -lbmpsaver

(7) Run. It takes quite a while to get the screen in. Let’s wait.  
The mark of the right bottom (the upper right corner of the color swan) flashes while processing.

(8) Transfer to PC because the file can be file with the name specified in /ram0/.  
(9) Run mkfent -r filename.fx and command line to convert.fx to.bin files.  
(9) filename.bmp.bin  
Change the extension to.bmp.

\===== === = if you send to PC with XMODEM

/ram0 and (4) together.  
(5) Change bs\_save\_screen() to bsc\_save  
The right-bottom (the upper right) mark is on when running. Wait for the PC side response.  
(If you do not respond for a minute, you can save it),  
Using the communication software compatible with XMODEM on PC (TeraTerm, etc.)  
Please receive the file. By the way, TransMagic can not be used.

\=====  Color   de hozon suru baai  =====

jouki no setsumei wo  ,  
bs\_save\_screen() 		-\> bsc\_save\_screen()  
bs\_save\_screen\_xmodem()	-\> bsc\_save\_screen\_xmodem()  
Please replace it with.  
bs\_set\_target() and bs\_sprite\_set\_range() are

\----------------------------------------------------------------------

□ Notes

This software is freeware.  
You can use it freely in the range of goodwill.  
However, any result arising from the use of the Software may be  
We are not responsible for any warranty or liability.  
Remodeling, reprinting, re-distribution, take author permission.

\----------------------------------------------------------------------

□ Updates

2000/12/26 How to make a difference in transparent color in 16 color mode (ver2.01)  
2000/12/24 Color official version (ver2.00)  
2000/12/16 Transparent color, border color bug fix. (ver2.00b2)  
2000/12/13 Change the configuration largely.  
Supports the beta version of the color library. XMODEM supported. (ver2.00b)  
2000/11/03 Source code, readme.txt slightly modified(ver 1.10)  
2000/09/12 Fixed because sprite clipping function was always enabled  
Fixed window clipping processing when using scroll function  
2000/09/11 Add bs\_set\_target()  
Fixed because sprite was not correctly corresponded to scrolling of screen.  
2000/07/29 Accelerate the acquisition of sprite  
2000/07/23 The number of the palette, the screen is 0-7, and sprite is 8-15  
I thought. Screen 0-15 fixed.  
2000/07/21 Bug fixes that sprite color cannot be acquired correctly  
Fixed a bug that freezes if /ram0/ is not enough  
2000/07/20 Fixed a bug that can not be recorded correctly except the multiple of 8 horizontal width  
Fix a phenomenon that freezes when trying to overwrite small files in size.  
Fixed a bug that SCREEN1 is not working properly  
2000/07/19 Create

---

[← WWGP catalogue](../README.md)
