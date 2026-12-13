# TrFont — Color Reduction Tool for WSC

**WonderWitch Grand Prix 2001, entry No. 134**

Kita-C

> Reduce image colors for WonderSwan Color. The tool is designed around the console's 224 by 144 display.

*Open*

## Download from Qute (original archive)

- [TrFont.lzh](http://wwgp.qute.co.jp/2001/entry/00134/TrFont.lzh) — Original package · 107.4 KiB

### More from Qute (1)

- [TrFont/Readme.txt](http://wwgp.qute.co.jp/2001/entry/00134/TrFont/Readme.txt) — Original document · 2.4 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| TrFont.lzh | `59cee6ccc0cd1af8fac3198dd65c450889b9ad527a918ce181835e5e5fb44117` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part C](http://wwgp.qute.co.jp/2001/entry2001c.zip)

## English reading copies

- [TrFont/Readme.txt](#trfont-readme-txt)

<a id="trfont-readme-txt"></a>

### TrFont/Readme.txt

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00134/TrFont/Readme.txt) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

TrFont — Color Reduction Tool for WSC  /  Readme.txt  
English reference translation  /  WWGP 2001-134

•Title  
TrFont

Converts the image data of the 15 color palette \*16 which can be viewed in WWC from a 24 bit color bitmap file.

•About the author  
Kita-C

•System requirements  
&nbsp;PC(Win2000)

•How to use  
Run Trnt from the console.

TrFont  \<bmp file(.bmp)\> \[text file\]

Specify the file you want to convert to bmp file with the r path  
Specify the output file name in the texfile file.When omitted, it is saved as a.h in the current.

Only 8x 24bit Windows standard bitmap files are available for convertible files.  
(We assume 224\*144, so please use the size as much as possible.)

The converted text file  
Array of Pallet Data (16\*16) unsigned short pal\[\]\[\]  
char palmask\[\]  
Pakd-color font data unsigned long bmp\[\]  
Image data width, vertical width bmp\_width, bmp\_height  
3 will be written.

How to actually display converted data in WW  
Look at the file hoge.c attached to the sample folder.  
You can see files (a.h) by compiling them in LSI-C in the same folder  
ruhazudesu .

If you do the same, you can use it for other programs.  
The sampling is displayed in the following functions:  
void print()  
{  
	int i, j;  
// set of fonts  
	wwc\_font\_set\_colordata( 0, bmp\_width \* bmp\_height, bmp);  
// palette setting  
	for ( i = 0; i \< 16; i++)  
	{  
		for ( j = 0; j \< 16; j++)  
			wwc\_palette\_set\_color( i, j, pal\[ i\]\[ j\]);  
	}

	for ( j = 0; j \< bmp\_height; j++)  
		for ( i = 0; i \< bmp\_width; i++)  
		{  
			int index = i + ( j \* bmp\_width);  
			screen\_fill\_char( SCREEN1, i, j, 1, 1, ( index \| ( (palmask\[ index\]) \<\< 9 )));  
		}  
}

palmask uses the palette in one-on-one, to the font chip of the font data.  
It is written. Use it to set it on the screen.

•Concept  
I thought and made for the transformation of the title and background picture of the game.

•Technical notes  
Extend the bitmap to 4096 by shifting 4 bits.  
8\*8 blocks with a fine chip to reduce each chip to 16 colors  
The color reduction method at this time is to make two weighted averages a new color that is similar.  
After the entire image is inserted, the respective chip pallet is integrated.  
This will also be the same as the previous one.  
The process has been finished where the chip pallet has 16 pieces.

•Other information  
I already made a software that is similar to some people,  
Unfortunately, it was the second roast.  
I have no time and I am regretful.  
I was glad to start making

---

[← WWGP catalogue](../README.md)
