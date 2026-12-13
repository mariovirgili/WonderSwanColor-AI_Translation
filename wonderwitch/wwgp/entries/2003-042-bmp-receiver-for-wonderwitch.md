# BMP receiver for WonderWitch

**WonderWitch Grand Prix 2003, entry No. 42**

wwcube · PC utility

> A PC utility that receives bitmap images from the handheld.

*Freestyle · \[PC\]*

## Download from Qute (original archive)

- [bmprecv\_wwgp2003.zip](http://wwgp.qute.co.jp/2003/entries/entries/00042/bmprecv_wwgp2003.zip) — Original package · 25.0 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| bmprecv\_wwgp2003.zip | `2acd27027191bab3d7a2d50e3e5f25e78f5ab264a5c9c345feeab131d73ebe89` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2003/entries/index.html)
- [Collection ZIP · 2003 · All entries](http://wwgp.qute.co.jp/2003/entries/wwgp2003entry.zip)

## English reading copies

- [bmprecv\_wwgp2003/README.txt](#bmprecv-wwgp2003-readme-txt)
- [bmprecv\_wwgp2003/bmprecv.txt](#bmprecv-wwgp2003-bmprecv-txt)

<a id="bmprecv-wwgp2003-readme-txt"></a>

### bmprecv\_wwgp2003/README.txt

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

BMP receiver for WonderWitch  /  README.txt  
English reference translation  /  WWGP 2003-42

\[Title\]  
&nbsp;&nbsp;BMP receiver for WonderWitch

\[Genre\]  
PC utility

\[About the author\]  
· Name, Pen name, Handle name etc  
&nbsp;&nbsp;&nbsp;&nbsp;wwcube

· Email address (optional)  
&nbsp;&nbsp;&nbsp;&nbsp;wwcube@yahoo.co.jp

· Home (Optional)  
&nbsp;&nbsp;&nbsp;&nbsp;http://www.geocities.co.jp/SiliconValley-Sunnyvale/6193/

· Other (Optional)

\[How to use\]

bin folder of WonderWitch, etc., to the folder specified in the environment variable PATH  
copy bmp-v.exe. \[bmprecv.exe\]

(1) Basic usage  
The program that communicates with WonderSwan, such as TransMagic and TeraTerm is  
Please stop.

BMPSaver XMODEM Transfer is stopped (the mark on the top right of the LCD)  
From Command Prompt

&nbsp;&nbsp;&nbsp;&nbsp;bmprecv -v

Press Enter to Strike.

• Marks on the upper right of WonderSwan LCD will be flashed and the transfer will be displayed.  
BMPSaver function is saved as a file name specified in the BMPSaber function.

(2) Call from make

Example 1: Save as the name specified in the function of BMPSaver

Add a rule like capture to Makefile.

\--- From here ---  
capture:  
	@bmprecv -v  
\---  End  ---

\* The blank before @ must be filled with \[TAB\].

BMPSaver XMODEM transfer is started

&nbsp;&nbsp;&nbsp;&nbsp;kmmake capture

You can start receiving.  
In the above example, the -v function is specified, so the details will be displayed during the transfer.  
The --f option is not specified, so the BMP file of the same name is  
If you already exist, save it with the file name with the number.

Example 2: Save with the name specified in Makefile

If you want to save bmpsaver.bmp in the capture folder  
Add the following rules:

\--- From here ---  
capture:  
	@bmprecv -v capture\\bmpsaver.bmp  
\---  End  ---

In this way, if you explicitly specify the file name  
Irere the filename specified in the BMPSaver function and specify it in bmp  
Save as filename. -f option is not available, so the same name file is  
automatically save by name like bmpsaver0000.bmp if existed  
saremasu  .

(3)Advanced Options

Format: bmp-v \[Option\] \[BMP File Name\]

\[BMP file name\]  
Specify the file name when saving.  
Default.  
If omitted, use the name specified in the function of BMPSaver.

\[Options\]  
You can specify the following options:

-com1 to -com256  
Specify serial port to use for transfer.  
If omitted, use the same port as TransMagic.

-9600 or 1600400  
Specify the transfer speed.  
If omitted, use the same speed as TransMagic.

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;-f  
If the file is saved, the file name is not present.  
If the file of the same name exists, it will automatically  
Create and save the file name with the four-digit number.

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;-v  
Output detailed information.

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;-h  
Displays how to use.

(4) Receive the saved files in /ram0

· Sending a bmp file stored in /ram0 in Meg to XMODEM  
· \[File\] - \[Save\]

and then execute bmp.

\* The bmpsv side is the same way as when the BMPSaver value is received.

\[System requirements\]  
Windows XP Home ServicePack 1 (Win32)

\[Model: WonderSwan, WonderSwan Color, PC, etc.\]  
&nbsp;&nbsp;PC

\[OS version\]  
&nbsp;&nbsp;Windows XP Home ServicePack 1

\[Others (Optional)\]

\[Concept (Optional)\]  
Beginners can also easily screen capture.  
BMPSaver\_IL

\[Appeal Point (Optional)\]  
It can be received almost completely automatically.

\[Technical Commentary (Optional)\]  
WonderWitch implements serial API compatible serial operation functions.  
WonderWitch simulator etc.

<a id="bmprecv-wwgp2003-bmprecv-txt"></a>

### bmprecv\_wwgp2003/bmprecv.txt

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

BMP receiver for WonderWitch  /  bmprecv.txt  
English reference translation  /  WWGP 2003-42

\============================================================================

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;BMP receiver for WonderWitch

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Copyright (C) 2003 wwcube@yahoo.co.jp

\============================================================================

\<Overview\>  
Limits when obtaining capture images using BMPSaver 2.03 IL version  
"/ram0 can not be saved, and XMODEM must be transferred directly"  
sonzai shimasu  .

I use make (kmmake.exe or smake.exe) in command prompt  
If you are developing, you can also receive the capture image in addition to make rules  
I tried to do it.

To receive the macro file of TeraTerm, mkfent -r to subsequent conversion  
I tried to use the COM port,  
I needed to change the file name and it was very troublesome.

So, from receiving fx files using XMODEM to taking out BMP  
I made commands that are easy to use in bulk.

\<System requirements\>  
· Windows XP Home ServicePack 1

\* Windows 2000, Me, etc. should work in Win32 environment  
It is not confirmed because there is no time.

\<Installation\>  
· In the folder specified in the environment variable PATH, such as the bin folder of WonderWitch  
copy bmp-v.exe. \[bmprecv.exe\]

\<How to use\>  
(1)Basics  
The program that communicates with WonderSwan, such as TransMagic and TeraTerm is  
Please stop.

BMPSaver XMODEM Transfer is stopped (the mark on the top right of the LCD)  
From Command Prompt

&nbsp;&nbsp;&nbsp;&nbsp;bmprecv -v

Press Enter to Strike.

• Marks on the upper right of WonderSwan LCD will be flashed and the transfer will be displayed.  
BMPSaver function is saved as a file name specified in the BMPSaber function.

(2) Call from make

Example 1: Save as the name specified in the function of BMPSaver

Add a rule like capture to Makefile.

\--- From here ---  
capture:  
	@bmprecv -v  
\---  End  ---

\* The blank before @ must be filled with \[TAB\].

BMPSaver XMODEM transfer is started

&nbsp;&nbsp;&nbsp;&nbsp;kmmake capture

You can start receiving.  
In the above example, the -v function is specified, so the details will be displayed during the transfer.  
The --f option is not specified, so the BMP file of the same name is  
If you already exist, save it with the file name with the number.

Example 2: Save with the name specified in Makefile

If you want to save bmpsaver.bmp in the capture folder  
Add the following rules:

\--- From here ---  
capture:  
	@bmprecv -v capture\\bmpsaver.bmp  
\---  End  ---

In this way, if you explicitly specify the file name  
Irere the filename specified in the BMPSaver function and specify it in bmp  
Save as filename. -f option is not available, so the same name file is  
automatically save by name like bmpsaver0000.bmp if existed  
saremasu  .

(3)Advanced Options

Format: bmp-v \[Option\] \[BMP File Name\]

\[BMP file name\]  
Specify the file name when saving.  
Default.  
If omitted, use the name specified in the function of BMPSaver.

\[Options\]  
You can specify the following options:

-com1 to -com256  
Specify serial port to use for transfer.  
If omitted, use the same port as TransMagic.

-9600 or 1600400  
Specify the transfer speed.  
If omitted, use the same speed as TransMagic.

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;-f  
If the file is saved, the file name is not present.  
If the file of the same name exists, it will automatically  
Create and save the file name with the four-digit number.

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;-v  
Output detailed information.

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;-h  
Displays how to use.

(4) Receive the saved files in /ram0

· Sending a bmp file stored in /ram0 in Meg to XMODEM  
· \[File\] - \[Save\]

and then execute bmp.

\* The bmpsv side is the same way as when the BMPSaver value is received.

\<Terms of Use\>

The Software shall be used freely as long as the following terms of use are agreed.  
can be done.

· This software is unguaranteed. Arayu resulted from using this software  
the author and the damages, including defects in the Software  
Qute Corporation is not responsible for any of the following.  
• The author and Qute Corporation even if the software has been found defects  
There is no obligation to determine its defects.  
· You must not delete the license condition display, the copyright notice of this software.  
• The Software is modified and released by other than the copyright holder, and Qute Corporation.  
If, the facts, changes, and contacts to the altered person are expressly in the attached document etc.  
Click here for details.  
· Author, and Qute Corporation, in the future, right to change the license terms  
and the thing that has.

\<Reference data\>  
· MSDN serial communication description  
· WonderWitch header file  
· WonderWitch mkfent source  
· Developed by Kazuhide Hatsuyama, Mr. Sonoda of Qute responded to IL  
Sources of BMPSaver 2.03  
· documentation included with the Broom of Waharaah  
· WonderWitch's TransMagic Options  
· GAE's wwPut optional specifications  
· Sasao's dos2ww optional specification

\<Getting the latest version\>  
We will distribute the following items.

&nbsp;&nbsp;&nbsp;&nbsp;http://www.geocities.co.jp/SiliconValley-Sunnyvale/6193/

\<Development environment\>  
· Microsoft Visual C++ 6.0 Standard Edition

\<Virus check\>  
· Norton AntiVirus 2003 (Virus definition file 2003/05/28)

\<Change History\>

2003/05/31 Version 1.00 First Release

---

[← WWGP catalogue](../README.md)
