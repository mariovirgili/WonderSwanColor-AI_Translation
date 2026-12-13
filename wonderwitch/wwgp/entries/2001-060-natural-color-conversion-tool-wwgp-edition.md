# Natural Color Conversion Tool (WWGP Edition)

**WonderWitch Grand Prix 2001, entry No. 60**

Naoto Honda (Wanderer)

> Convert images for the WonderSwan Color display. This is the special competition edition.

*Open · 2 FX*

## Download from Qute (original archive)

- [colorcnv.lzh](http://wwgp.qute.co.jp/2001/entry/00060/colorcnv.lzh) — Original package · 361.5 KiB

### Individual WonderWitch files (2)

A single FX file may need other resources. The original package keeps the files together.

- [colorcnv/fcview/fcview.fx](http://wwgp.qute.co.jp/2001/entry/00060/colorcnv/fcview/fcview.fx) — FX · 3.6 KiB
- [colorcnv/sample/preview.fx](http://wwgp.qute.co.jp/2001/entry/00060/colorcnv/sample/preview.fx) — FX · 17.8 KiB

### More from Qute (1)

- [colorcnv/README.htm](http://wwgp.qute.co.jp/2001/entry/00060/colorcnv/README.htm) — Original document · 848 B

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| colorcnv.lzh | `ab5f35340f6d5c78a5ab27db20ae92a5d4cce4364539ef1ac03ba4c89148a9fb` |
| fcview.fx | `26e833b0b3f3e8fe50baee5358c76c2ba3ce97fb3126412fa5ad345ba9e8f856` |
| preview.fx | `3f7215b090ea61b36a03cb8192a4a29bdab4b7bef821954f06adc8e9c705f9ac` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part B](http://wwgp.qute.co.jp/2001/entry2001b.zip)

## English reading copies

- [colorcnv/README.htm](#colorcnv-readme-htm)
- [colorcnv/filelist.txt](#colorcnv-filelist-txt)
- [colorcnv/manual/about.html](#colorcnv-manual-about-html)
- [colorcnv/manual/appeal.html](#colorcnv-manual-appeal-html)
- [colorcnv/manual/author.html](#colorcnv-manual-author-html)
- [colorcnv/manual/concept.html](#colorcnv-manual-concept-html)
- [colorcnv/manual/howtouse.htm](#colorcnv-manual-howtouse-htm)
- [colorcnv/manual/kankyou.html](#colorcnv-manual-kankyou-html)
- [colorcnv/manual/howtouse2.html](#colorcnv-manual-howtouse2-html)
- [colorcnv/manual/technical.html](#colorcnv-manual-technical-html)

<a id="colorcnv-readme-htm"></a>

### colorcnv/README.htm

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00060/colorcnv/README.htm) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Manual Top Page  
WonderSwan Color Natural Color Conversion Tool WWGP Version  
About this software \| How to use  
\| Operating environment \| Concept  
\| APPAATION POINT \| Technical Information  
\| Author Information  
Copyright (C) 2001 N.Honda

<a id="colorcnv-filelist-txt"></a>

### colorcnv/filelist.txt

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Natural Color Conversion Tool (WWGP Edition)  /  filelist.txt  
English reference translation  /  WWGP 2001-60

File included in this archive

colorcnv.exe Natural color conversion tool WWGP application body  
README.html Natural Color Conversion Tool Cure  
fcview folder Natural color image resource simple viewing tool "natural color BIYUWA" related file set  
sample folder Use of data output in C language source format Sample program  
Manual folder Natural color conversion tool curation residual file set  
filelist.txt file

<a id="colorcnv-manual-about-html"></a>

### colorcnv/manual/about.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

About this software  
About this software  
This software "natural color conversion tool" generates the data necessary to make image display (natural color display and name) of the image quality close to the 4096 color simultaneous display on WonderWitch color, is a PC application software.  
Works on Windows, BMP file color reduction · convert, natural color display support resource file, or C language source format.  
Simple tool to check the output resource file on WonderSwan Color, bring "natural color wrinkles" to appendix.  
toppupeeji ni modoru  
Copyright (C) 2001 N.Honda

<a id="colorcnv-manual-appeal-html"></a>

### colorcnv/manual/appeal.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Highlights  
Highlights  
Beauty of image after conversion  
WonderSwan Color Hardware has the potential, I think I pulled it to the closest point.  
The image display of frame buffer type such as PC and the image quality without a large difference are reproduced.  
Although the error spread method is used, due to the ingenuity of the conversion algorithm, the noise characteristic of the error spread is almost unprecedented.  
Simplicity of the Suvarnabh program  
The program on the side of the swan that is required to display natural colors is about the specification of the pallet number for each character, and there is no significant difference between the normal screen display. This indicates that you can easily incorporate into game software and other software.  
Data size  
Even if it is 16 colors, there is no significant difference in the data size required for display. This will be a great advantage if it is applied to actual game production etc.  
toppupeeji ni modoru  
Copyright (C) 2001 N.Honda

<a id="colorcnv-manual-author-html"></a>

### colorcnv/manual/author.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

About the author  
About the author  
Name  
Naoto Honda (Wanderer)  
Website  
http://members.nbci.com/wwwitch/  
Email  
wanderer@po.sakura.ne.jp  
Program History  
Long (distance, length)  
toppupeeji he modoru  
Copyright (C) 2001 N.Honda

<a id="colorcnv-manual-concept-html"></a>

### colorcnv/manual/concept.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Concept  
Concept  
WonderWitch Color can be set to up to 240 colors (except border colors). If you have this color number, it should be possible to display full color images without losing the image quality.  
However, because there is actually a limitation on the allocation of pallets, it is difficult to make images using 240 colors manually and can not be supported by existing color reduction tools (but I do not know that there may be a corresponding tool). I decided to make a dedicated tool.  
4096 color display has no appropriate name, so it is called "natural color display".  
The concept of the production was as follows.  
Natural color display is not an experimental project, it can be used as a material for game production  
WonderSwan does not handle complex processing  
Because it may take time to convert data, pursuing image quality  
The palette number to be used, the color number can be set  
Supports transparent color and can be used to generate sprite data  
Resource format, C language source format  
Not only Hobby, but also professional commercial base software production  
toppupeeji ni modoru  
Copyright (C) 2001 N.Honda

<a id="colorcnv-manual-howtouse-htm"></a>

### colorcnv/manual/howtouse.htm

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

How to use  
How to use natural color conversion tool  
Basic conversion · Flow of display  
Click here for the menu · dialog  
Try to use it for no time  
You can also specify detailed images when converting images, but there are some difficult parts if you do not understand the meaning of parameters, so first we show basic usage.  
Convertible images  
The image file in the BMP format of Windows, the size is vertical, and the double of the 8 horizontally can be used.  
First, prepare the same as the screen size of WonderSwan, 224×144 pixels.  
Loading Images  
Select "File -\> Open" from the menu, or click "Open BMP File" in the toolbar, the dialog of file selection will open, so select the BMP file you want to convert.  
The imported BMP file is displayed in a wind of the 3.5-inch disk icon.  
Convert images  
Select "Reduction→Discolor Run" from the menu or click "Recolor" button on the toolbar, the following dialog box will appear.  
Please set the following.  
Number of pallets  
16  
Number of colors  
15  
Color number start  
1  
Use transparent color  
Not check  
Improve error  
Check  
Calculator  
High speed · Low precision calculation  
The initial setting is the state above.  
Once you have confirmed the settings, click the "Run" button. Make the image conversion.  
Convert takes a little time. Celeron300A rating is around 10 seconds to 20 seconds.  
Once the conversion is complete, the image after the conversion will appear in the wind of the WonderSwan icon.  
Save images after conversion  
After clicking and choosing the image after the conversion, select "File -\> Save as Resource", or click "Save as Resource" from the toolbar, the following save dialog will appear.  
Click the "Save" button as it is.  
Display converted images with WonderSwan  
Since the file is saved in the same folder as the image that the data after the conversion has been imported, fcview.fx (natural color BIYUWA) included with this file and archive  
''' to WonderSwan Color.  
After transfer, when you start "natural color BIYUWA" with WonderSwan Color, the file list of the file extension '.fr' will be displayed. Please select the file you have transferred earlier. The converted image will appear.  
toppupeeji he modoru  
Copyright (C) 2001 N.Honda

<a id="colorcnv-manual-kankyou-html"></a>

### colorcnv/manual/kankyou.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

System requirements  
System requirements  
Supported hardware  
"Natural Color Conversion Tool" is used on PC that Windows works. The included image resource viewing tool "Natral Color BYUWA" works on WonderWitch color.  
Please use the PC as fast as possible, and use the model with 128M or more memory.  
OS version  
"Natural Color Conversion Tool" is produced on Windows 98, which is tested. If you are Windows version of Windows, I think that it works on other versions. (Unconfirmed)  
"Natural Color Buc" works on FreyaOS 1.1.0.  
Top  
Copyright (C) 2001 N.Honda

<a id="colorcnv-manual-howtouse2-html"></a>

### colorcnv/manual/howtouse2.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Detailed usage  
Menu · Default dialog  
Menu  
File  
To open  
Import BMP files to be converted. The BMP files can be converted only to 8 times larger than the size. The number of colors may be limited.  
Save as a resource  
Save images after conversion, in natural color-enabled resource format.  
Save as C language source  
Save the image after conversion in the source file format of the C language. The generated data is not easy to use, so please rewrite the definition name and etc. as necessary.  
Save as bitmap  
Save the image display after conversion, simulated on Windows in BMP format.  
Exit  
ending program.  
Reduced colours  
Color reduction  
Run image conversion.  
Wind  
The general MDI application software, is the MDI wind operation command.  
Help  
Version Information  
Displays the version of "Natural Color Conversion Tool".  
Conversion Settings dialog  
Number of pallets  
Specify the number of pallets to be used for image conversion.  
Number of colors  
In the palette, specify the number of colors to use.  
Color number start  
Specify how many colors you use in the palette.  
0 color is used as transparent color, so it usually sets 1 or more.  
Color number and color number cannot be changed to more than 16.  
Use transparent color  
In the original image, check when you want to treat certain colors as transparent color.  
If you specify a transparent color, in the preview wind of the image after conversion, the transparent part is displayed with a gray check pattern.  
RGB  
Specify RGB of color to be transparent when using transparent color.  
You can specify the '$' value in your head.  
The color part specified is mapped to Color number 0.  
Improve error  
Perform intermittent display by error spread.  
Some images do not cause errors or spread, and some are converted to beautiful.  
Calculator  
The RGB value of the pixel, 4bit with high speed · low accuracy operation, and 6bit with low speed · high precision operation.  
This is also a case where the low precision can be converted to beautifully depending on the image.  
Save Settings dialog  
File name  
The file name to save the data after conversion.  
The same folder as the original image, the file name that matches the file name with the file name is set.  
If you want to change, click the "Browse" button next to it.  
Data format  
Specify the format of the data to be saved.  
16 color color mode 3,2,1 plane can be selected if the number of colors is set to 8,4,2 colors or less in the conversion setting.  
In that case, normal data will not be generated if the color number start + color number is not 8,4,2 or less.  
Resource ID  
Specify the resource ID to be filled with resource file.  
You can specify the '$' value in your head.  
If you save it in C-language source format, you can not specify it.  
toppupeeji ni modoru  
Copyright (C) 2001 N.Honda

<a id="colorcnv-manual-technical-html"></a>

### colorcnv/manual/technical.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Technical information  
Technical information  
Conversion algorithm  
Call for the center of the color of the display for each character, and reduce it until the number of pallets is less.  
Then, the character is different from each group of "a character that is likely to be used similar colors".  
We will ask for a group of colors used for each group, and the color will be reduced until the number of colors per pallet is less.  
Each group generates a palette, so map to the closest color of the palette for each pixel.  
In fact, the optimization of the pallet or error spread, because the transparent color processing etc. is in, it is a little more complex.  
The color reduction process uses vector quantiization methods, using hierarchical clustering algorithms to generate vector tables.  
Although median cuts are generally generated more expensive data, it takes time because it requires a half-side calculation.  
The palette of WonderSwan Color is 4bit accuracy, so it is processed after rounding the RGB value of the pixel from 8bit to 4/6bit.  
To prevent the complication of errors, the calculation itself is done with 8bit accuracy.  
Natural color-enabled resource format  
+0  
WORD magic  
"FR" resource file  
Common resource headers  
+2  
WORD type  
"FC" Identify natural color image data  
+4  
WORD size  
Total resource size including headers (in 16 bytes)  
+6  
short id  
Resource ID number  
+8  
BYTE width  
Image horizontal width (8 dots)  
Adding your own  
+9  
BYTE height  
Image height: 2 dots unit)  
+A  
BYTE format  
Image Format  
0:16 Color Punt Color Mode  
1:16 Color Mode 4 Plain  
2:16 Color Mode 3 Plain  
3:16 Color Mode 2 Plain  
4:16 Color Mode 1 Plain  
+B  
BYTE reserved  
Reservation  
+C  
BYTE colorfrom  
Color number start position  
+D  
BYTE colorsize  
Colors per pallet  
+E  
BYTE palettefrom  
Start position of pallet number  
+F  
BYTE palettenum  
Number of pallets  
+10  
BYTE palettecompress  
Compression format of pallet (0: uncompressed)  
+11  
BYTE imagecompress  
Image body compression format (0: uncompressed)  
WORD palette  
Pallet data (repeat the required number)  
BYTE palettemap  
Pallet map (repeat the required number)  
BYTE imagebody  
Image data body (repeat the required number)  
toppupeeji ni modoru  
Copyright (C) 2001 N.Honda

---

[← WWGP catalogue](../README.md)
