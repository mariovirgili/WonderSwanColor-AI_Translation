# A Beginner's Guide to WonderWitch

**WonderWitch Grand Prix 2002, entry No. 40**

Kazuhisa Kobayashi · Tutorial

> An introductory website covering the development environment, drawing routines and practical examples.

*Tools · 1 FR*

## Download from Qute (original archive)

- [ws-web.LZH](http://wwgp.qute.co.jp/2002/entry/00040/ws-web.LZH) — Original package · 697.3 KiB

### More from Qute (1)

- [ws-web/readme.txt](http://wwgp.qute.co.jp/2002/entry/00040/ws-web/readme.txt) — Original document · 607 B

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| ws-web.LZH | `6ca36815041d1c1dac9e65aef64a866864d3b4bcd86d84b7e5fe0abceb6509bf` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2002/allworks.htm)
- [Collection ZIP · 2002 · Tools](http://wwgp.qute.co.jp/2002/entry/wwgp2002_tool_entry.zip)

## English reading copies

- [ws-web/readme.txt](#ws-web-readme-txt)
- [ws-web/kaihatu/wwl07/Tools/MMage033/doc/README.htm](#ws-web-kaihatu-wwl07-tools-mmage033-doc-readme-htm)
- [ws-web/ws-top.html](#ws-web-ws-top-html)
- [ws-web/ws-link.html](#ws-web-ws-link-html)
- [ws-web/ws-menu.html](#ws-web-ws-menu-html)
- [ws-web/ws-smps.html](#ws-web-ws-smps-html)
- [ws-web/ws-index.html](#ws-web-ws-index-html)
- [ws-web/ws-link2.html](#ws-web-ws-link2-html)
- [ws-web/key/key.html](#ws-web-key-key-html)
- [ws-web/scr/scr.html](#ws-web-scr-scr-html)
- [ws-web/char/char.html](#ws-web-char-char-html)
- [ws-web/text/text.html](#ws-web-text-text-html)
- [ws-web/screen/screen.html](#ws-web-screen-screen-html)
- [ws-web/sound/sound1.html](#ws-web-sound-sound1-html)
- [ws-web/sound/sound2.html](#ws-web-sound-sound2-html)
- [ws-web/sprite/sprite.html](#ws-web-sprite-sprite-html)
- [ws-web/charrev/charrev.html](#ws-web-charrev-charrev-html)
- [ws-web/colchar/colchar.html](#ws-web-colchar-colchar-html)
- [ws-web/chardisp/chardisp.html](#ws-web-chardisp-chardisp-html)
- [ws-web/kaihatu/ws-kaihatu.html](#ws-web-kaihatu-ws-kaihatu-html)
- [ws-web/kaihatu/wwl07/Tools/wwput/wwPut.txt](#ws-web-kaihatu-wwl07-tools-wwput-wwput-txt)
- [ws-web/kaihatu/wwl07/Tools/MMage033/COPYING.txt](#ws-web-kaihatu-wwl07-tools-mmage033-copying-txt)

<a id="ws-web-readme-txt"></a>

### ws-web/readme.txt

[Original on Qute](http://wwgp.qute.co.jp/2002/entry/00040/ws-web/readme.txt) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

A Beginner's Guide to WonderWitch  /  readme.txt  
English reference translation  /  WWGP 2002-40

Title

WonderSwan programming for beginners

Genre

tutorial, sample collection

About the author

Name, Kazuhisa KOBAY

Email

&nbsp;&nbsp;kassan@po4.lcv.ne.jp

Website

&nbsp;&nbsp;http://www.bi.wakwak.com/~kassan/prog

Other information \*

How to use

View in browser, sample can be DL

System requirements

Browsers that can be used frames

Operating model (PC)

OS version

Windows

Other information \*  
Concept

WonderSwan programming

Highlights

I was trying to make a simple sample.

Technical notes \*

<a id="ws-web-kaihatu-wwl07-tools-mmage033-doc-readme-htm"></a>

### ws-web/kaihatu/wwl07/Tools/MMage033/doc/README.htm

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

WonderMage - WonderWitch emulator on Win32 -  
MiracleMage - WonderWitch emulator on Win32 -  
version 0.33 Readme.htm  
Last update 4/18/2001  
System requirements  
DirectX is set up and is expected to work with Win32 environment (Windows95/98/NT/2000). Developed in Windows 2000, Windows98/NT (SP)  
The operation in the environment is confirmed. DirectX is ok if it is 5.0 or higher, but it may work even in previous versions. However, screen mode is  
16-bit Color Please try it more (not working in 256 colors, sintered).  
2bytes You need Erisa font to display characters (see sections of how to use for more information).  
Also, the binary release from version0.33 is compiled with MingW, and to run  
MSVCRT.DLL is required (MSVCRT. DLL if OS version is Windows 98 or later)  
should be installed as standard). If MSVCRT.DLL is not available, download from here.  
How to use  
MiracleMage runs WonderWitch operating environment on Windows-based OS  
This is an emulator for reprogramming on PC. To use it, first of all, WonderWitch  
You need an application (.fx file) that works above. Also, you need to have a Erisan font to show 2bytes characters. The way to set up a font is:  
Download Original Version of Erisa Font (elisa100.lzh) from Erisa font website  
Unfold the downloaded file, and then EL-S100.FNT file in it  
Copy to the same folder as MMage.exe  
at OK.  
First, run MMage.exe. The title screen will appear.  
Select Open from File menu here, or choose WonderWitch application you want to work, or drag and drop files to this window. After the file is read, the following window appears, so WonderWitch  
If you want to specify an argument to the application, enter here. Press OK or return key if you don’t need it (you can also pass this step by setting).  
After the input is finished, the execution will start immediately. For example, the WonderWitch  
Select SAM&PLE (WWitch\\contrib\\games\\xmas\_lcc.fx) to display the following screen.  
WonderWitch key input is done by the PC keyboard. WonderWitch keys and  
The PC key is as follows.  
WonderWitch Key  
Supported PC Key  
KEY\_UP1  
On the cursor key  
KEY\_RIGHT1  
Right cursor key  
KEY\_DOWN1  
Under Cursor Key  
KEY\_LEFT1  
Cursor key left  
KEY\_UP2  
'I' key  
KEY\_RIGHT2  
'L' key  
KEY\_DOWN2  
'K' key  
KEY\_LEFT2  
'J' key  
KEY\_A  
Space or 'Z' key  
KEY\_B  
'X' key  
KEY\_START  
TAB Key  
For example, if you press the TAB key on the title screen of SAM&PLE,  
This screen will allow you to move the character with the cursor key and jump it with the space key.  
Emulation of File System  
The micleMage version0.20 emulation of the file system is implemented. WonderWitch  
/rom0 and /ram0 are "current directory \\rom0", "current directory\\ram0"  
Map to. The directory mapped can be set to arbitrary. WonderWitch  
Files in the application are placed in these directories.  
This is done as a file operation.  
File system emulation is not complete yet, testing is not enough. mmap()  
is not implemented.  
The file name of MiracleMage is used as is the file name of Windows. WonderWitch  
filename is 16bytes, so the filename is the beginning of the Windows filename.  
16bytes is a file name recognized by MiracleMage.  
The mapped Windows file does not need to include the header of the WonderWitch transfer format (.fx) file (mkfent  
(and not). Also, even if the mkfent file is present, the header 128bytes will not be considered as header. In future releases, fx  
The file with the extension is expected to be a specification that is considered to be with the header.  
MiracleMage  
You can configure MiracleMage from the file menu settings. Configuration information is in the current directory.  
saved in a file called mmage.ini.  
Other information  
MiracleMage is freeware. It does not guarantee any warranty. The author is not responsible for any damages caused by this software.  
GNU General Public License is a license. You can re-publish or modify the license.  
See COPYING.  
For information about MiracleMage, please see the following page.  
http://www04.u-page.so-net.ne.jp/td5/zry/WonderWitch/  
Also, to aim for a better tool, opinions from users, requests, behavior/bug report, I would like you to send us.  
Copyright 2001 Tomoyuki 'ZRY' Nakano.  
feedback:zry@td5.so-net.ne.jp

<a id="ws-web-ws-top-html"></a>

### ws-web/ws-top.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Bandai's mobile game console " WonderSwan".  
LCD screen is also wide, it is quite excellent to operate with a single battery.  
This WonderSwan program development kit is named "WonderWitch" from Qute  
It is released. This is a simple and easy development using C language.  
This page explains WonderSwan's grading while showing simple sample.  
I have a deeper memorable and more important element, but I can’t explain it easily.  
The description of this is that WonderWitch is installed on your PC.  
(C:\\wwitch)  
Revision history  
sample program  
2002/ 5/ 10  
Sound1, 2 Up  
2002/ 5/ 7  
sprite display, key input processing up  
2002/ 4/ 19  
Text display, Screen function up  
2002/ 4/ 16  
Character display, Inverted display up  
2002/ 4/ 15  
Development environment, display function, character font up  
2002/ 4/ 10  
Home page production started  
2002/ 4/ 5

<a id="ws-web-ws-link-html"></a>

### ws-web/ws-link.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

WonderWitch (WonderSwan) related links  
WonderWitch Manual  
Manual with WondewWitch  
Support Website  
Qute Corporation Official Site  
WONDER WITCH LINK SITE!  
You can register your format genre by clicking the link. Very rich information.  
Beginner programming  
GAMESPOT's simple sample for beginners  
WonderWitch.com  
WonderWitch Communication Portal Site for Users

<a id="ws-web-ws-menu-html"></a>

### ws-web/ws-menu.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

WonderSwan  
Scripting  
Becoming a pupil (of)  
Home  
My Development Environment  
Link  
Sample List  
Printing display function  
Character Font  
Character display  
Character Inverted Display  
Display text  
Screen Capability  
High Bay Light Display  
Processing key input  
Sound1  
Sound 2

<a id="ws-web-ws-smps-html"></a>

### ws-web/ws-smps.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Sample program  
Download the sample program at once (89KB)  
(Please decompress to myprog folder. Each sample will create a folder)  
Character  
8 x 8 dot character display  
Large character display (8 x 8 dots or more)  
mono-n-character display (black and white 2 values)  
Color character ( mono-nine, 4th floor) display  
Shows a few characters  
8×8 dot character inverted display  
Large character (8×8 or more) flip display  
Text  
Show "Hello"  
Check the mechanism of text display  
Display numbers (integer numbers)  
Display text in scope  
Screen  
Screen Display/Hide  
Screen 2 Wind Function (Show outside)  
Screen Scroll  
Screen scroll 2 ( Shooting game wind)  
Wind function + scroll (sintered wind)  
Scrolling screen with key input  
Move sprite by screen scroll + key input  
Sprite  
sprite settings/display  
Sprite Transfer  
Screen scroll 2 ( Shooting game wind)  
Move sprite with key input  
Move sprite by screen scroll + key input  
Key (input)  
Check key input  
Scrolling screen with key input  
Move sprite with key input  
Move sprite by screen scroll + key input  
Change frequency with key input  
Use Sweep (fractional change)  
Sound  
Output frequency 440Hz (d sound)  
Change frequency with key input  
Use Sweep (fractional change)  
Music Macro Language  
Sound Effect  
Play BGM to sound effects  
Convert Wave files to resource file and ring them  
Scroll while sounding

<a id="ws-web-ws-index-html"></a>

### ws-web/ws-index.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

This tutorial has two starting pages. Open the topic list or the introduction below.

<a id="ws-web-ws-link2-html"></a>

### ws-web/ws-link2.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

WonderWitch (WonderSwan) related links  
Support Website  
Qute Corporation Official Site  
WONDER WITCH LINK SITE!  
You can register your format genre by clicking the link. Very rich information.  
Beginner programming  
GAMESPOT's simple sample for beginners  
WonderWitch.com  
WonderWitch Communication Portal Site for Users  
Nanashi-soft  
There are also explanations of the gameboy Advance and P/ECE as well as WonderSwan. I have introduced the porting in my own software.  
Witch Craft  
"Sunday BIOS's brilliant day"is a detailed introduction of the installation and the game production. Failure to talk is also very helpful page.  
WonderWitch Program  
WonderWitch is a practical program.  
In the game, it is a good example..  
HRA's room  
There is an effort to create "Packman" tradoki games in the "Let's Programming!" section.  
WonderWitch Institute  
Tips and downloads for your own software.

<a id="ws-web-key-key-html"></a>

### ws-web/key/key.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Processing key input  
Key placement and seizure data value  
WonderSwan is installed on the main body, X (upper and lower), Y (upper or lower), A, B, and,  
You can get the pressed state of each button of START. You can not get the state of the SOUND button.  
The value of the slewing is defined in key.h as follows, using the key sss function  
You can get this information.  
\#define KEY\_START 0x002  
\#define KEY\_A 0x004  
\#define KEY\_B 0x008  
\#define KEY\_UP1 0x010  
\#define KEY\_RIGHT1 0x020  
\#define KEY\_DOWN1 0x040  
\#define KEY\_LEFT1 0x080  
\#define KEY\_UP2 0x100  
\#define KEY\_RIGHT2 0x200  
\#define KEY\_DOWN2 0x400  
\#define KEY\_LEFT2 0x800  
Check key input  
Let's check key inputs in a simple program. The function used is  
"key\_press\_check()" returns the current key state.  
There is also a "key\_wait()" that returns the value. Both values are the same.  
text\_put\_numeric is a function that displays the number.  
In this example, the value of the key pressed is displayed in the fourth digit of the digit.  
Supports multiple key scans. For example, X1 button and A button are used simultaneously.  
KEY\_A(0x0004) and KEY\_UP1(0x0010) are displayed.  
END WITH START KEY.  
\#include \<sys/bios.h\>  
void main(void)  
{  
int k;  
text\_screen\_init();  
while( (k=key\_press\_check()) != KEY\_START ){  
text\_put\_numeric(1,1,4,NUM\_HEXA \| NUM\_PADZERO ,k);  
}  
}  
Scrolling screen with key input  
Set the character like the figure to the screen, scroll by the left and right key input.  
Data is seamlessly (remove the bounce) on the left and right of the figure.  
\#include \<sys/bios.h\>  
\#include "yama.h"  
unsigned yama\[yama\_width \* yama\_height\];  
void main()  
{  
int x,i,k;  
for(i=0;i\<yama\_width \* yama\_height;i++)  
yama\[i\]=i+1;  
font\_set\_colordata(1, yama\_width \* yama\_height, bmp\_yama);  
screen\_set\_char(SCREEN2, 0, 6, yama\_width , yama\_height , yama);  
x=0;  
while( (k=key\_press\_check()) != KEY\_START ){  
switch (k) {  
case KEY\_LEFT1: x--; break;  
case KEY\_RIGHT1:x++; break;  
}  
screen\_set\_scroll(SCREEN2, x, 0);  
sys\_wait(1);  
}  
}  
Move sprite with key input  
This is a sample that moves sprite by the upper and lower left and right press of the X-group key.  
key input, the "key\_press\_check()" function to scan the current key state  
return value is common to key\_wait().  
END WITH START Ki. If you don't set the time delay (sys\_wait), the move will be  
GET STARTED  
In the actual machine, the screen of the OS is displayed on screen 1 and the sprite is moved.  
\#include \<sys/bios.h\>  
\#include "witch.h"  
int sprite\_set(int, int, int, int, int);  
void main()  
{  
int i,x,y,k;  
display\_control( DCM\_SCR1 \| DCM\_SPR );  
font\_set\_colordata(1, witch\_width \* witch\_height, bmp\_witch);  
for(i=0;i\<16;i++)  
sprite\_set\_char(i,(i+1) \| 4\<\<9 \| CFM\_SPR\_UPPER);  
sprite\_set\_range( 0, 16 );  
x=100; y=70;  
while((k=key\_press\_check()) != KEY\_START){  
switch (k) {  
case KEY\_UP1 : y-=1; break;  
case KEY\_DOWN1 : y+=1; break;  
case KEY\_LEFT1 : x-=1; break;  
case KEY\_RIGHT1: x+=1; break;  
}  
sprite\_set(x,y,witch\_width,witch\_height,0);  
sys\_wait(1);  
}  
}  
int sprite\_set(int x, int y, int width, int height, int no)  
{  
int i,j;  
for ( i=0; i\<height; i++ ) {  
for ( j=0; j\<width; j++ ) {  
sprite\_set\_location( no+i\*width+j, x+j\*8, y+i\*8 );  
}  
}  
}  
Screen scroll + sprite move  
Move sprite on the screen scrolling.  
The program is a feeling that the witch fly in the mountain scenery.  
\#include \<sys/bios.h\>  
int sprite\_set(int, int, int, int, int);  
\#include "witch.h"  
unsigned witch\[witch\_width \* witch\_height\];  
\#include "yama.h"  
unsigned yama\[yama\_width \* yama\_height\];  
void main()  
{  
int x,y,i,j,sx,k;  
display\_control( DCM\_SCR2 \| DCM\_SPR );  
font\_set\_colordata(1, witch\_width \* witch\_height, bmp\_witch);  
for(i=0;i\<16;i++)  
sprite\_set\_char(i,(i+1) \| 4\<\<9 \| CFM\_SPR\_UPPER);  
sprite\_set\_range( 0, 16 );  
x=100; y=40;  
for ( i=0; i\<4; i++ ) {  
for ( j=0; j\<4; j++ ) {  
sprite\_set\_location( i\*4+j, x+j\*8, y+i\*8 );  
}  
}  
font\_set\_colordata(17, yama\_width \* yama\_height, bmp\_yama);  
for(i=0;i\<yama\_width \* yama\_height;i++)  
yama\[i\]=i+17;  
screen\_set\_char(SCREEN2, 0, 6, yama\_width , yama\_height , yama);  
sx=0;  
while((k=key\_press\_check()) != KEY\_START){  
switch (k) {  
case KEY\_UP1: y-=1; break;  
case KEY\_DOWN1:y+=1; break;  
case KEY\_LEFT1: x-=1; break;  
case KEY\_RIGHT1:x+=1; break;  
}  
sprite\_set(x, y, witch\_width, witch\_height, 0 );  
sx=sx\>254?0:sx+1;  
screen\_set\_scroll(SCREEN2, sx, 0);  
sys\_wait(2);  
}  
}  
int sprite\_set(int x, int y, int width, int height, int no)  
{  
int i,j;  
for ( i=0; i\<height; i++ ) {  
for ( j=0; j\<width; j++ ) {  
sprite\_set\_location( no+i\*width+j, x+j\*8, y+i\*8 );  
}  
}  
}

<a id="ws-web-scr-scr-html"></a>

### ws-web/scr/scr.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Screen Convenient Function  
Color: Color:  
WonderWitch has two screens: screen 1 and two. This is a character.  
programming static lights used to move.  
Screen 2 always appears overlapped on screen 1 but the screen 2 display  
Turn off and turn off screen 1 display.  
sprite can set the display position between screen 1 and 2.  
Also, the character to display can be set with "transparent color", and the part is shown with the screen below.  
If the transparent color is set to screen 1, it will be pre-set color called border color.  
Screen Display/Hide  
Screen display/hide setting is done by the "display\_control" function.  
In fact, as it is actually being proclaimed in "sys/disp.h", it is described as in the example.  
\#define DCM\_SCR1 0x0001  
\#define DCM\_SCR2 0x0002  
\#define DCM\_SPR 0x0004  
\#define DCM\_SPR\_WIN 0x0008  
\#define DCM\_SCR2\_WIN\_INSIDE 0x0020  
\#define DCM\_SCR2\_WIN\_OUTSIDE 0x0030  
\#include \<sys/bios.h\>  
void main(void)  
{  
display\_control( DCM\_SCR1 \| DCM\_SCR2 \| DCM\_SCR2\_WIN\_INSIDE );  
......  
...  
Screen 2 Wind Function (Show outside)  
Draw a character on screen 1 and set the wind to screen 2  
Display screen 1 by increasing. AO opening etc.  
It is a effect that seems to be used.  
\#include  
\#include "fuuka.h" /\* Created with bmpcnv \*/  
void main()  
{  
unsigned fuuka\[28 \* 18\];  
int i;  
for(i=1;i\<=28 \* 18;i++)  
fuuka\[i-1\]=i;  
font\_set\_colordata(1, 28 \* 18, bmp\_fuuka);  
screen\_set\_char(SCREEN1, 0, 0, 28, 18 fuuka); /\* Character setting for screen 1 \*/  
key\_wait(); /\* Waiting for key \*/  
display\_control( DCM\_SCR1 \| DCM\_ SCR2 \| DCM \_ SCR2 \_ WIN \_ OUTSIDE ); /\* Display Settings \*/  
for(i=144/2;i\>=0;i--){  
screen2\_set\_window(i, i, 28\*8-i\*2, 18\*8-e\*2); /\* Big \*/  
sys\_wait(1); /\* Time delay \*/  
}  
key\_wait(); /\* Waiting for key \*/  
}  
→  
Screen Scroll  
Hardware scrolling feature for screens1 and screen2,  
You can set the range that actually appears on the LCD panel in one dot.  
Scroll down and disconnect from the screen, and connect to the opposite side.  
Set the character like the figure to the screen, and scroll it repeatedly from right to left.  
Data is seamlessly (remove the bounce) on the left and right of the figure.  
\#include \<sys/bios.h\>  
\#include "yama.h"  
unsigned yama\[yama\_width \* yama\_height\];  
void main()  
{  
int x,i;  
for(i=0;i\<yama\_width \* yama\_height;i++)  
yama\[i\]=i+1;  
font\_set\_colordata(1, yama\_width \* yama\_height, bmp\_yama);  
screen\_set\_char(SCREEN2, 0, 6, yama\_width , yama\_height , yama);  
x=0;  
while( key\_press\_check() == 0 ){ /\* ending if the key is pressed \*/  
x = x\>254? 0 : x+1 ; /\* Return coordinates Not required? \*/  
screen\_set\_scroll(SCREEN2, x, 0); /\* scroll(absolute coordinate value) \*/  
sys\_wait(2); /\* Time delay \*/  
}  
}  
Screen scroll 2 ( Shooting game wind)  
The rocket will fly the space space that will scatter the stars. The two stars characters are random numbers  
sloping to the screen, scrolling it. As the rocket is moving in the Y button input  
Accelerate scrolling. It is finished with START key.  
\#include \<sys/bios.h\>  
\#include "star0.h"  
\#include "star1.h"  
unsigned star0\[\]={2};  
unsigned star1\[\]={3};  
\#include "rocket.h"  
unsigned char bmp\_black\[\]={ 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF };  
void main()  
{  
int x,y,i,j,k;  
display\_control( DCM\_SCR2 \| DCM\_SPR );  
font\_set\_monodata( 1, 1, bmp\_black); /\* Background black \*/  
font\_set\_colordata( 2, 1, bmp\_star0); /\* ;  
font\_set\_colordata( 3, 1, bmp\_star1); /\* star (usu. excluding the Sun) \*/  
font\_set\_colordata('''); /\* Rocket \*/  
for(i=0;i\<16;i++)  
sprite\_set\_char(i,(i+4) \| 4\<\<9 \| CFM\_SPR\_UPPER);  
sprite\_set\_range( 0, 16 );  
screen\_fill\_char(SCREEN2, 0, 0, 32, 32, 1); /\* black all \*/  
for(i=0;i\<200;i++){  
x = rand() % 31;  
y = rand() % 31;  
star0\[0\]= 2 \| (rand()%3)\<\<14;  
if(i\<180)  
screen\_set\_char(SCREEN2, x, y, 1, 1 )  
else  
screen\_set\_char(SCREEN2, x, y, 1, 1 ); /\* Show big stars \*/  
}  
x=30; y=56; /\* Show the rocket \*/  
for ( i=0; i\<4; i++ ) {  
for ( j=0; j\<4; j++ ) {  
sprite\_set\_location( i\*4+j, x+j\*8, y+i\*8 );  
}  
}  
x=0; y=0;  
while( (k=key\_press\_check() )!= KEY\_START ){ /\* END by START button \*/  
switch (k) {  
case KEY\_RIGHT2:x+=1; break; /\* scroll by key input \*/  
case KEY\_DOWN2: y+=1; break;  
case KEY\_UP2: y-=1; break;  
}  
x+=1; /\* scroll to always move \*/  
screen\_set\_scroll(SCREEN2, x, y);  
sys\_wait(2); /\* Time delay \*/  
}  
}  
Wind function + scroll (sintered wind)  
Set the simple map data in an array, and display the map on the left side of the screen with a block.  
scroll the map with the key input of the upper and lower sides, x and y on the right side of the screen  
Displays scroll values.  
\#include \<sys/bios.h\>  
\#include "b.h"  
unsigned b\[\]={1,2,3,4};  
unsigned short bmp\_clr\[\] = {0x0000, 0x0000, 0x0000, 0x0000};  
int m\[\]\[16\]={  
{1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1},  
{1,0,0,0,1,0,1,0,0,1,0,0,0,0,0,1},  
{1,0,1,0,1,0,0,1,0,1,0,1,1,1,0,1},  
{1,0,1,0,0,0,1,1,0,1,0,1,0,1,0,1},  
{1,0,1,1,1,1,0,0,0,1,0,1,0,0,0,1},  
{1,0,0,0,0,0,1,0,1,1,0,1,1,0,1,1},  
{1,1,0,1,1,0,1,0,1,1,0,1,1,0,1,1},  
{1,1,0,1,1,0,0,0,0,0,0,0,0,0,0,1},  
{1,1,0,1,1,0,1,1,0,1,0,1,0,1,0,1},  
{1,0,0,0,0,0,1,0,0,1,0,0,0,1,0,1},  
{1,0,1,1,1,0,1,1,0,1,0,1,0,0,0,1},  
{1,0,1,0,0,0,0,0,0,0,0,1,0,1,1,1},  
{1,0,0,0,1,1,1,0,1,0,1,1,0,0,0,1},  
{1,0,0,1,1,1,1,0,1,0,0,1,0,1,0,1},  
{1,1,0,0,0,0,0,0,0,1,0,0,0,1,0,1},  
{1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1},  
};  
void main()  
{  
int x,y,k;  
font\_set\_monodata(0, 1, bmp\_clr);  
screen\_fill\_char(SCREEN1, 0,0,32,32,0);  
display\_control( DCM\_SCR1 \| DCM\_SCR2 \| DCM\_SCR2\_WIN\_OUTSIDE );  
screen2\_set\_window(0, 0, 18\*8, 18\*8);  
text\_window\_init(18,0,8,18,5);  
text\_put\_string(1,5," "WonderSwan");  
font\_set\_colordata(1, b\_width \* b\_height, bmp\_b);  
for(y=0;y\<16;y++){  
for(x=0;x\<16;x++){  
if(m\[y\]\[x\]==1)  
screen\_set\_char(SCREEN1, x\*2, y\*2, b\_width , b\_height , b);  
}  
}  
x=0; y=0;  
while( (k=key\_wait()) != KEY\_START ){  
switch (k) {  
case KEY\_LEFT1: if(x\>0) x-=16;  
break;  
case KEY\_RIGHT1:if(x\<256-18\*8) x+=16;  
break;  
case KEY\_DOWN1: if(y\<256-144) y+=16;  
break;  
case KEY\_UP1: if(y\>0) y-=16;  
break;  
}  
screen\_set\_scroll(SCREEN1, x, y);  
text\_put\_numeric(1,7,5,NUM\_ALIGN\_RIGHT,x);  
text\_put\_numeric(1,9,5,NUM\_ALIGN\_RIGHT,y);  
}  
}

<a id="ws-web-char-char-html"></a>

### ws-web/char/char.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Character font settings  
mono-n-data (black and white 2 values)  
black and white two-value mono-character fonts, complex pallets are not very related,  
Because it is relatively easy to think, first try this.  
Designing characters like the figure below, and how to make this appear on the screen  
unsigned char bmp\_m\[\] = {  
0x3C, 0x7E, 0x93, 0xDB, 0xFF, 0xFF, 0xFF, 0xDB  
};  
Convert 2 black and white data to sampling 2 digits.  
2Set data to array.  
(In fact, this part is done with "Bmpcnv" which comes with WonderWitch)  
font\_set\_monodata(2, 1, bmp\_m);  
3. Tap the number of characters font and register.  
In this example, we set the contents of the "bmp\_m" array that was declared in "2" to "1" character font.  
unsigned m\[\] = { 2 }; /\* m\[0\]=2; \*/  
The data shown on the 4 screen is not only the character font number, but the following information is set to 2 bytes (unsigned type), giving that address.  
· Character Font Number  
· Pallet number (see below)  
· Reversal information  
· Vertical reversal information  
Normally, since 8 x 8 dots use larger characters, the more information is taken as "array" to give that first address. This time, I coding it accordingly.  
screen\_set\_char(SCREEN2, 3, 1, 1, 1, m);  
5Set the data to the screen where it is prepared.  
In this example, the contents of the data array m are displayed in the character coordinate position of "hortior 3, vertical 1" of screen 2  
"1 column horizontal, 1 line vertical" is expanded.  
\#include \<sys/bios.h\>  
unsigned char bmp\_m\[\] = {  
0x3C, 0x7E, 0x93, 0xDB, 0xFF, 0xFF, 0xFF, 0xDB  
};  
void main()  
{  
unsigned m\[\] = { 2 };  
font\_set\_monodata(2, 1, bmp\_m);  
screen\_set\_char(SCREEN2, 3 , 1, 1 , 1 , m);  
key\_wait();  
}  
This is the case when you set the above description to program.  
The last "key\_wait();" will be pressed until the program is finished  
Wait. It is because the execution result can not be confirmed if it ends immediately.  
Large character (8 x 8 dots or more)  
The character font setting and display of 8×8 dot or higher is as follows.  
The character unit is 8 x 8 dots, so it is possible to set only the double of 8 vertical and horizontal.  
This is divided into 8×8 by one, and then register to the character font.  
Since data conversion is very difficult in manual calculation, use the accessory tool "Bmpcnv" bitmap converter.  
Creates a 32x32 dot "Witch.bmp" data file "witch.h".  
witch.h  
\#define witch\_width 4  
\#define witch\_height 4  
unsigned char bmp\_witch\[\] = {  
0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,  
0x00, 0x00, 0x01, 0x03, 0x07, 0x0F, 0x1F, 0x3F,  
0x40, 0xC0, 0xE0, 0xF0, 0xF8, 0xFC, 0xFE, 0xFF,  
0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,  
0x00, 0x0F, 0x1F, 0x01, 0x03, 0x07, 0x0D, 0x18,  
0x7F, 0xFF, 0xFF, 0x90, 0x26, 0x26, 0x46, 0x80,  
0xFF, 0xFF, 0xFF, 0x02, 0x19, 0x19, 0x18, 0x00,  
0x80, 0xFC, 0xFE, 0x60, 0x30, 0x38, 0xAC, 0x46,  
0x30, 0x21, 0x02, 0xF8, 0x8E, 0x83, 0x81, 0xCD,  
0xE0, 0x1F, 0x01, 0x03, 0x07, 0x07, 0x4F, 0x3F,  
0x01, 0xFE, 0xE0, 0xF0, 0xF8, 0xFC, 0xFE, 0xFD,  
0xC3, 0x21, 0x10, 0x10, 0x08, 0x00, 0x01, 0x03,  
0x47, 0x73, 0x1E, 0x00, 0x00, 0x00, 0x00, 0x00,  
0x1F, 0xCF, 0x77, 0x1F, 0x00, 0x00, 0x00, 0x00,  
0xFC, 0xFC, 0xF8, 0xFF, 0x30, 0x17, 0x1F, 0x1C,  
0xFE, 0x48, 0xC8, 0x38, 0x00, 0x00, 0x00, 0x00,  
};  
will be generated as such header files when converted.  
witch\_width is the number of horizontal characters (width dots/8)  
witch\_height is the number of vertical characters (number of vertical dots/8)  
is a constant that represents. (\_width, to the bitmap file name)  
\_height is added)  
The actual data is set to bmp\_witch array.  
witch.c  
\#include \<sys/bios.h\>  
\#include "witch.h"  
void main()  
{  
unsigned witch\[\] = {  
1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16  
};  
font\_set\_monodata(1, witch\_width, witch\_height, bmp\_witch);  
screen\_set\_char(SCREEN2, 0, 0, witch\_width , witch\_height , witch);  
key\_wait();  
}  
"1" to "16" characters, "witch.h"  
set the contents of the array "bmp\_witch" that has been declared.  
When using the palette of 0, the data to be displayed is the array content of "witch".  
Screen 2"W2, Vertical 1" character coordinate position, Data array witch content  
"1 column horizontal, 1 line vertical" is expanded.

<a id="ws-web-text-text-html"></a>

### ws-web/text/text.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Display text  
Text display  
Start by displaying "Hello" on screen at first in any language.  
WonderWitch sample has also "hello", which is actually like  
The character is displayed in the flow.  
\#include \<sys/bios.h\>  
void main(void)  
{  
text\_set\_screen(SCREEN2); 1 Specify text display screen  
text\_screen\_init(); Set 2 screen for text  
text\_put\_string(5, 5, "Hello Wonder!!");  
key\_wait();  
}  
1text\_set\_screen(SCREEN2) Screen 2 for character display.  
2text\_screen\_init()  
You can display the character of horizontal 28 and vertical 18. text\_screen\_init()  
When executed, the character font number "8~511" (28×18=504 pieces) "blame"  
The character is layed on the screen.  
In other words, 504 characters can be defined by 512 characters for text  
If you are not, you can only use 8 left.  
3text\_put\_string(5, 5, "Hello Wonder Swan !!");  
Displays the character of "Hello Wonder" from the position of 5, vertical 5, horizontal of the character coordinate.  
This is redefined characters set at specified positions with character data such as "H""e  
sugimasen  .  
In other words, displaying characters is to the characters that are layed on the screen, and character data (character)  
redefining.  
The characters used in WonderSwan are 8x8 dots free Japanese fonts  
"Erisa Font"  
be  .  
This means that one character is the same size as one character.  
The following program is created to try, and the 8 characters are set.  
Displays the location of the screen position 0,0.  
\#include \<sys/bios.h\>  
unsigned char bmp\_m\[\] = {  
0x3C, 0x7E, 0x93, 0xDB, 0xFF, 0xFF, 0xFF, 0xDB  
};  
void main(void)  
{  
text\_set\_screen(SCREEN2);  
text\_screen\_init();  
text\_put\_string(5, 5, "Hello Wonder Swan !!");  
font\_set\_monodata(8, 1, bmp\_m);  
key\_wait();  
}  
Display of numbers (integer number)  
To display a number (integer) on the screen, use the text\_put\_numeric function.  
text\_put\_numeric(X coordinate, Y coordinate, display digit number, format, number)  
Formats are specified in combinations of bit patterns like diagrams.  
In fact, we use this feature because it is defined as in text.h as follows:  
\#define NUM\_HEXA 0x01  
\#define NUM\_PADZERO 0x02  
\#define NUM\_PADSPACE 0x00  
\#define NUM\_ALIGN\_LEFT 0x04  
\#define NUM\_ALIGN\_RIGHT 0x00  
\#define NUM\_SIGNED 0x08  
\#define NUM\_STORE 0x80  
The only integer value can be displayed.  
\#include \<sys/bios.h\>  
void main(void)  
{  
int a=255;  
double b=3.141592;  
text\_set\_screen(SCREEN2);  
text\_screen\_init();  
text\_put\_numeric(5, 2, 5, 0, a);  
text\_put\_numeric(5, 3, 5, NUM\_HEXA, a);  
text\_put\_numeric(5, 4, 5, NUM\_HEXA \| NUM\_PADZERO, a);  
text\_put\_numeric(5, 6, 5, 0, b);  
key\_wait();  
}  
Display text in scope  
As in this example, to initialize the specified range of the screen for text display  
text\_window\_init.  
text\_window\_init(hortior start position,vertical start position,hortior width,vertical width,bass font)  
The base font is the first character font number to lay on the screen  
Specify the number. In this example, use up to 4 in the block character  
This page has been automatically translated. Please note that it may differ from the original.  
The coordinates specified by text\_put\_string are "0,0" at the top left of the window set.  
ninarimasu  .  
\#include \<sys/bios.h\>  
\#include "block.h"  
unsigned block\[\] = {1,2,3,4};  
void main()  
{  
int x,y;  
font\_set\_colordata(1, 2\*2, bmp\_block);  
for(y=0;y\<18;y+=2)  
for(x=0;x\<28;x+=2)  
screen\_set\_char(SCREEN2, x, y, 2, 2 )  
text\_window\_init(2, 12, 24, 5, 5); /\* Initialize text window \*/  
text\_put\_string(1, 1,"Little 20XXXX");  
text\_put\_string(1, 2," " The story of WonderSwan is now, wa  
key\_wait();  
}

<a id="ws-web-screen-screen-html"></a>

### ws-web/screen/screen.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

WonderSwan Display Function  
Screen  
WonderSwan Display Panel Size 224 pixels horizontal, 144 pixels vertical  
be  .  
256×256 transparent sheet, called screen is actually drawn  
This is a picture that looks like a red part of the figure.  
Shooting game is used for displaying graphics that do not require much detailed movements over the entire screen, such as backgrounds of the game or maps of the role playing game.  
\* For characters with motion, use the "sprite" function to describe later.  
Screen 2 is always displayed before screen 1. Therefore, if there is an opaque graphics on screen 2, the graphics on screen 1 of that part is hidden in screen 2, it will disappear on screen.  
Also, screen 2 also has a window function. The window function is a function that only displays either inside or outside the specified rectangle area.  
Since the display range is found as transparent, graphics in the back of the screen 2 will be displayed.  
Text is drawn to screen 2 by standard.  
In addition, the hardware scroll feature enables you to set the range that is actually displayed on the LCD panel in one dot.  
The scroll amount of the screen (red part) is large as shown in the figure, even when it is seen from the panel  
, The swelling part is displayed in the state (blue part) that turns to the reverse side.  
Therefore, if the screen is drawn on all, the blank part can not be made on the display panel.  
Character  
In PCs, I draw lines and circles and configure the screen. In WonderSwan,  
8×8 dot graphics Set bitmap fonts called "character" as a single unit, and use this.  
Characters are represented by a combination of characters fonts representing shapes and characters color palettes representing colors (see below). You can set 512 characters from 0 to 511.  
Also, the set pattern is reversed left and right, upper and lower reverse, can be.  
The character fonts set are placed on the screen as shown in the figure below. (The following is how to set the fonts)  
\* When starting the program, the character set to 0 is displayed on all screens. (Is the "0" data set to all screens????)  
Screen (Character coordinate)  
256 x 256 pixels screen sets 1024 characters of 32 x 32 as shown in the figure  
You can do it.  
You can also set the role-playing game map.  
LCD and Pallet  
The LCD panel of WonderSwan (mono-n type) has a 16-storey expression in mono-n, but there is a limit that only the 8-storey tone can be displayed simultaneously. This 8th floor is called "LCD color map".  
It is best to re-set this by using the image data, but it is quite difficult to select the color you need.  
This page uses the standard settings.  
In programming, these data can be expressed as "color" for mono-number data of 2 black and white values.  
Character Color Palette (Initial)  
In addition, in the 8th floor tone that can be colored simultaneously on this panel, you can set the character font to one.  
The 4th floor is only. You must choose the color from 16 to 8, 8 to 4, and it is difficult for beginners.  
The combination of the 4th floor tone is called "character color palette", from 0 to 15  
16 different settings  
Each pallet number is set to a combination like a figure.  
In addition, the color number is used instead of using the LCD color number (0 to 7 ounces) for the color character font data setting (color of each dot).  
Thus, the same character font can also change the palette, which can change the color of the display.  
Pallet No. 0  
Pallet No.10

<a id="ws-web-sound-sound1-html"></a>

### ws-web/sound/sound1.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Sound1  
WonderSwan Sound Source  
WonderSwan has 4 PCM sources. Each channel can have a different sound source, and they are synthesized.  
The data required to sound is waveform data, volume data, and channel used.  
Waveform data is represented by 4bit x 32step, 16 bytes, and can be set to different waveforms for each channel.  
Also, three channels other than Channel 1 are, in addition to the basic sound source function, each has individual addition functions.  
Adding feature by channel  
Channel 1 (without) : 3  
Direct output of channel 2 voice 8bit sampling data (switch)  
You can convert and use data such as WAV files.  
Channel 3 Sweep Frequency is a function that changes in a constant time span.  
You can set the sound effects interesting.  
Channel 4 Noise 8 types of noises to generate selected type of noise (switch)  
How to sound is 1 use sound control BIOS, 2 included sound in direct library  
There are two ways to use (sound.il). One is to control the BIOS directly, only the executable  
works, but 2 forwards the supplied driver to the body and works.  
Use Sound Control TESS  
The procedure to output sound using the sound control sss is as follows.  
sound\_init();  
Sound BIOS initialization.  
Turn off all the sound and clear the waveform table  
sound\_set\_output( 0x01 );  
bit Description  
0 Output setting Set output from the main unit mono · speaker. Output when 1.  
2-1 Main unit output scale settings in sound output data 11bit, select the 8bit area used for output from the main unit mono speaker. Small volume sound data, small values when outputting large volumes, large volume sound data and large values when output with small volumes.  
00 Output D0~D7  
01 Output D1~D8  
10 Output D2~D9  
11 Output D3~D10  
3 External output settings Set output from external pod · stereo. Output when 1.  
4-7 Bookings are reserved by the system. Please set 0.  
Set the output destination of the sound, scaling when the main unit is output.  
In this example, only the speaker output is set.  
unsigned char wave\[\] = {  
0xa8, 0xdc, 0xee, 0xef, 0xde, 0xbc, 0x9a, 0x89,  
0x67, 0x56, 0x34, 0x12, 0x01, 0x11, 0x32, 0x75,  
};  
......  
......  
sound\_set\_wave( 0, wave );  
0 8 16 24 step  
F □□□□□□■□□□□□□□□□□□□□□□□□□□□□□□□□  
E □□□□■■□■■□□□□□□□□□□□□□□□□□□□□□□□  
D □□□■□□□□□■□□□□□□□□□□□□□□□□□□□□□□  
C □□■□□□□□□□■□□□□□□□□□□□□□□□□□□□□□  
B □□□□□□□□□□□■□□□□□□□□□□□□□□□□□□□□  
A □■□□□□□□□□□□■□□□□□□□□□□□□□□□□□□□  
9 □□□□□□□□□□□□□■■□□□□□□□□□□□□□□□□□  
8 ■□□□□□□□□□□□□□□■□□□□□□□□□□□□□□□□  
7 □□□□□□□□□□□□□□□□■□□□□□□□□□□□□□□■  
6 □□□□□□□□□□□□□□□□□■■□□□□□□□□□□□□□  
5 □□□□□□□□□□□□□□□□□□□■□□□□□□□□□□■□  
4 □□□□□□□□□□□□□□□□□□□□■□□□□□□□□□□□  
3 □□□□□□□□□□□□□□□□□□□□□■□□□□□□□■□□  
2 □□□□□□□□□□□□□□□□□□□□□□■□□□□□■□□□  
1 □□□□□□□□□□□□□□□□□□□□□□□■■□■■□□□□  
0 □□□□□□□□□□□□□□□□□□□□□□□□□■□□□□□□  
vol 8ACDEEFEEDCBA9987665432110112357  
Set waveform data.  
Configuring waveform data (0 to 3 channels, 1 channel,...),  
Specify the first address of the waveform data to be set.  
Waveform data is a format that is 16byte bytes.  
Stores even step in lower 4 bits of each byte, odd step data in upper 4 bits  
Initialize the waveform data like the left figure, as in the example, and specify it.  
sound\_set\_volume( 0, 0x55 );  
Set the output volume of the sound channel.  
Configure volume (0 to 3 channels, 1 channel,...)  
Specify the output volume of the left and right in 4 bits.  
The upper 4 bit is left channel, the lower 4 bit is the output volume of the right channel.  
When using channel 2 in voice mode, use all 8bits to give voice data.  
pitch=-(3072000L/(32\*f)-2048);  
sound\_set\_pitch( 0, pitch );  
Output frequency f is required by the following expressions.  
f = 3.072x10 6 ÷ ((2048 - N) x 32 ) Hz  
Give this a frequency f, and convert it to a expression that asks N  
N = -( 3072000L ÷ ( 32 \* f ) - 2048 );  
tonarimasu  .  
Set the output frequency of the sound channel 1~4.  
Channels that set frequency (0 to 3 channels, 1 channel,...),  
Specify the waveform frequency of 32step to set in SOUND\_SET\_WAVE on the lower 11 bit.  
If the SWEEP mode is set to Channel 3, set by this feature  
The frequency is the initial frequency at the start of the sweep.  
sound\_set\_channel( 0x0001 );  
bit Contents  
0 Set the output of the channel 1. Output when the value is 1.  
Set output of 1 channel 2. Output when 1 is.  
If the channel 2 is in voice mode, the specification of this bit is ignored and always output.  
Set the output of 2 channels 3. Output when 1 is.  
3 Set the output of channel 4. Output when 1 is.  
4 Reservation is made by the system. Please set 0.  
Set the voice mode of 5 channels 2. When it is 1 it will be voice mode.  
Set the 6-channel 3 sweet function. Enable when one.  
Set the noise mode of 7 channels 4. When it is 1 it will be the noise mode.  
Set the channel mode, output.  
In this example, simply, the output of the channel 1 is specified.  
this creates sound,  
Keep ringing until another data is output.  
The program to output frequency 440Hz (do no sound) is as follows.  
\#include \<sys/bios.h\>  
unsigned char wave\[\] = {  
0xa8, 0xdc, 0xee, 0xef, 0xde, 0xbc, 0x9a, 0x89, waveform data  
0x67, 0x56, 0x34, 0x12, 0x01, 0x11, 0x32, 0x75,  
};  
void main()  
{  
int pitch,f = 440; frequency 440Hz  
sound\_init(); 1 Sound initialization  
sound\_set\_output( 0x01 ); 2 sound output destination setting (body, external)  
sound\_set\_wave( 0, wave ); 3 Setting waveform data  
sound\_set\_volume( 0, 0x55 ); 4 boume setting  
pitch=-(3072000L/(32\*f)-2048); Frequency value  
sound\_set\_pitch( 0, pitch ); Set 5 output frequency  
sound\_set\_channel( 0x0001 ); set the mode of 6 channels, output  
key\_wait(); wait for key input  
sound\_set\_channel( 0x0000 ); off sound output  
}  
Change frequency with key input  
Change output frequency with UP and DOWN key.  
Displays frequency values on the screen.  
END WITH START  
\#include \<sys/bios.h\>  
unsigned char wave\[\] = {  
0xa8, 0xdc, 0xee, 0xef, 0xde, 0xbc, 0x9a, 0x89,  
0x67, 0x56, 0x34, 0x12, 0x01, 0x11, 0x32, 0x75,  
};  
void main()  
{  
int pitch,f = 440;  
int k;  
text\_screen\_init();  
sound\_init();  
sound\_set\_output( 0x01 );  
sound\_set\_wave( 0, wave );  
sound\_set\_volume( 0, 0x55 );  
sound\_set\_channel( 0x0001 );  
while( (k=key\_wait()) != KEY\_START ){  
switch(k){  
case KEY\_UP1 : f++; break;  
case KEY\_DOWN1 : f--; break;  
}  
text\_put\_numeric( 1, 1, 4, 0, f );  
pitch=-(3072000L/(32\*f)-2048);  
sound\_set\_pitch( 0, pitch );  
}  
sound\_set\_channel( 0x0000 );  
}  
Use Sweep (fractional change)  
Sweep is a feature that is assigned to Channel 3 only,  
The output frequency is set to the specified step · time, and it is in addition to the set value continuous.  
You can output sound like "Hu~uun" that seems to be effective sound.  
Use the sound\_set\_sweep function to set the sweep.  
sound\_set\_sweep(Sweep value, step time )  
Sweep value ranges from 128 (0x80) to +127 (0x7F)  
Step time ranges 0~31  
The output frequency is expressed in the N of time interval T = 2.667 x (N + 1) ms.  
In this example, the UP,DOWN key alone frequency change, the Sweep value change while holding the A button,  
Step time values are changed while holding the B button. END with START key.  
\#include \<sys/bios.h\>  
unsigned char wave\[\] = {  
0xa8, 0xdc, 0xee, 0xef, 0xde, 0xbc, 0x9a, 0x89,  
0x67, 0x56, 0x34, 0x12, 0x01, 0x11, 0x32, 0x75,  
};  
void main()  
{  
int pitch,f = 440,sw = 0, st=1;  
int k;  
text\_screen\_init();  
/\*1234567890123456789012345\*/  
text\_put\_string(1,1,"frequency sweep step");  
sound\_init();  
sound\_set\_output( 0x01 );  
sound\_set\_wave( 2, wave ); /\* channel3 \*/  
sound\_set\_volume( 2, 0x55 );  
sound\_set\_channel( 0x44 ); /\* channel3 sweep on \*/  
while( (k=key\_press\_check()) != KEY\_START ){  
switch(k){  
case KEY\_UP1 : f++; break;  
case KEY\_DOWN1 : f=f\>1?f-1:1; break;  
case KEY\_A \| KEY\_UP1 : sw=sw\<127?sw+1:127; break;  
case KEY\_A \| KEY\_DOWN1 : sw=sw\>-128?sw-1:-128;break;  
case KEY\_B \| KEY\_UP1 : st=st\<31?st+1:31; break;  
case KEY\_B \| KEY\_DOWN1 : st=st\>0?st-1:0; break;  
}  
if( k != 0 ){  
text\_put\_numeric( 3, 3, 4, 0, f );  
text\_put\_numeric(13, 3, 4, NUM\_SIGNED, sw );  
text\_put\_numeric( 19, 3, 4, 0, st );  
text\_put\_numeric( 23, 3, 4, 0, 2.667\*(st+1) );  
pitch=-(3072000L/(32\*f)-2048);  
sound\_set\_pitch( 2, pitch );  
sound\_set\_sweep(sw, st);  
sys\_wait(5);  
}  
}  
sound\_set\_channel( 0x0000 );  
}

<a id="ws-web-sound-sound2-html"></a>

### ws-web/sound/sound2.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Sound 2  
Use Indirect Library  
Soundin Direct Library (soundIL) is a driver that performs music based on the performance data by using the slank interrupt. We have a detailed explanation in WonderWitch manual for SoundIL usage. Here are some examples of actual programming.  
Preparation for indirect library use  
To use the sound-indirect library, you need to prepare the following.  
Transfer the SoundIL body (sound.il) in the 1WWitch/il/sound directory to the WonderSwan body.  
Copy il\_sound.h in the 2WWitch/il/sound directory to the include directory.  
Music Macro Language  
Sound Indirect Library is used as a cell phone ringtone data, BGM (4 tracks), sound effects (2 tracks)  
can be output as  
An example of repeating Dremi Fasolashi (CDEFGAB) as a BGM (P.S.) is shown.  
\#include \<sys/bios.h\>  
\#include \<il\_sound.h\>  
SoundIL soundIL;  
static BYTE buf\[1000\]; /\* buffer for data \*/  
void main()  
{  
if ( open\_sound\_il(&soundIL) != E\_FS\_SUCCESS ) {  
return; /\* No driver exists \*/  
}  
sounddrv\_init(); /\* Ensuring work for drivers \*/  
sound\_open(); /\* Start sampling \*/  
parse\_mml( buf, "#1CDEFGAB", 0 ); /\* Stores the performance data to the buffer \*/  
bgm\_play( buf, P.O.P.); /\* BGM start playing(loop) \*/  
key\_wait(); /\* Waiting for key \*/  
sound\_close(); /\* sampling stop \*/  
sounddrv\_n(); /\* Open work for drivers \*/  
}  
\#include \<il\_sound.h\>  
SoundIL soundIL;  
static BYTE buf\[1000\];  
The program using sound driver includes il\_sound.h.  
Defining global variables that are the functions table of SoundIL  
The function of sound driver is macro-defined in il\_sound.h, which is actually called via the function table of soundIL  
Ensure buffers for playing data.  
if ( open\_sound\_il(&soundIL) != E\_FS\_SUCCESS ) {  
return;  
}  
Open sound driver. If the driver does not exist (if not in the main ROM)  
ending program.  
sounddrv\_init();  
sound\_open();  
256+16 bytes for sound driver. If you already have a securing, you will not do anything.  
Set the timer interrupt of the game LANK, making it possible to play.  
If sounddrv\_init() is not executed, call sounddrv-init();  
parse\_mml( buf, "#1CDEFGAB", 0 );  
Analyze MML text and convert it to sequence resources, and store it in the buffer.  
The last value is 0=BGM, 0 except = maximum number of sound effects.  
In this example, we have set the sound of the Doremi Fasolasi to #1 (Channel 1).  
bgm\_play( buf, PLAY\_LOOP );  
Start playing BGM. P.O.\_LOOP is in play mode, only once in 0, will be playing repeatedly in 1.  
sound\_close();  
sounddrv\_release();  
Stop the timer interrupt of the program LANK.  
If sound\_open() is called overlapping, you must call sound\_close() the same number of times.  
Opens work for sound driver.  
Sound Effect  
In the following example, by pushing the key, it sounds a simple sound effect (MML).  
The effect sound is set to Channel 3 and output by se\_play function. The second value is  
The number of sound effects (0 to 0) that is registered.  
\#include \<sys/bios.h\>  
\#include \<il\_sound.h\>  
static BYTE buf\[1000\];  
SoundIL soundIL;  
void main(void)  
{  
if ( open\_sound\_il( &soundIL ) != E\_FS\_SUCCESS )  
return;  
sounddrv\_init();  
sound\_open();  
parse\_mml( buf, "#3C40B40", 1 ); /\* Register one sound \*/  
while(key\_wait()!= KEY\_START ){ /\* When the key is pressed \*/  
se\_play(buf, 0); /\* 0  
}  
sound\_close();  
sounddrv\_release();  
}  
Play BGM to sound effects  
The following program is an example of playing BGM.  
\#include \<sys/bios.h\>  
\#include \<il\_sound.h\>  
static BYTE bgmbuf\[500\],sebuf\[500\];  
SoundIL soundIL;  
void main(void)  
{  
if ( open\_sound\_il( &soundIL ) != E\_FS\_SUCCESS )  
return;  
sounddrv\_init();  
sound\_open();  
parse\_mml( bgmbuf, "#1CDEFGAB", 0 ); /\* Store BGM data to buffer \*/  
parse\_mml( sebuf, "#3C40B40", 1 ); /\* Store sound effects data to buffer \*/  
bgm\_play( bgmbuf, p.c.) ); /\* BGM start playing(loop) \*/  
while(key\_wait()!= KEY\_START ){ /\* When the key is pressed \*/  
se\_play(sebuf, 0); /\* Sound effects\*/  
}  
sound\_close();  
sounddrv\_release();  
}  
Convert Wave files to resource file and ring them  
The program that reads the resource file.  
Wave file format "8bit, '12KHz'" which can be used in WonderSwan with sound recorder etc.  
Then, convert the included tool to resource file (.fr) using Sndcnv.  
The resource file you created is forwarded to WonderSwan.  
\#include "il\_sound.h"  
\#include "sys/bios.h"  
\#include "stdio.h"  
static BYTE buf\[20000\];  
SoundIL soundIL;  
void main(void)  
{  
int iFd;  
if ( open\_sound\_il( &soundIL ) != E\_FS\_SUCCESS )  
return;  
sounddrv\_init();  
sound\_open();  
if((iFd = open("abu.fr", FMODE\_R, 0)) \>= 0) {  
read(iFd,buf, 20000 ); /\* Open resource file \*/  
close(iFd);  
}  
while(key\_wait() != KEY\_START) {  
voice\_play (buf, 0); /\* PCM Voice Play \*/  
} /\* Parameter 0 is not used \*/  
sound\_close();  
sounddrv\_release();  
}  
Scroll while sounding  
I tried to sound in the sample of "Space Flight" introduced in "Screen Function".  
Just repeatedly playing, but it is a bit of a ambience.  
\#include "sys/bios.h"  
\#include "stdlib.h"  
\#include "il\_sound.h"  
static BYTE bgmbuf\[500\];  
SoundIL soundIL;  
\#include "star0.h"  
\#include "star1.h"  
unsigned star0\[\]={2};  
unsigned star1\[\]={3};  
\#include "rocket.h"  
unsigned char bmp\_black\[\]={ 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF };  
void main()  
{  
int x,y,i,j,k;  
display\_control( DCM\_SCR2 \| DCM\_SPR );  
font\_set\_monodata( 1, 1, bmp\_black); /\* Background black \*/  
font\_set\_colordata( 2, 1, bmp\_star0); /\* ;  
font\_set\_colordata( 3, 1, bmp\_star1); /\* star (usu. excluding the Sun) \*/  
font\_set\_colordata('''); /\* Rocket \*/  
for(i=0;i\<16;i++)  
sprite\_set\_char(i,(i+4) \| 4\<\<9 \| CFM\_SPR\_UPPER);  
sprite\_set\_range( 0, 16 );  
screen\_fill\_char(SCREEN2, 0, 0, 32, 32, 1); /\* black all \*/  
for(i=0;i\<200;i++){  
x = rand() % 31;  
y = rand() % 31;  
star0\[0\]= 2 \| (rand()%3)\<\<14;  
if(i\<180)  
screen\_set\_char(SCREEN2, x, y, 1, 1 )  
else  
screen\_set\_char(SCREEN2, x, y, 1, 1 ); /\* Show big stars \*/  
}  
x=30; y=56; /\* Show the rocket \*/  
for ( i=0; i\<4; i++ ) {  
for ( j=0; j\<4; j++ ) {  
sprite\_set\_location( i\*4+j, x+j\*8, y+i\*8 );  
}  
}  
if ( open\_sound\_il( &soundIL ) != E\_FS\_SUCCESS )  
return;  
sounddrv\_init();  
sound\_open(); /\* Stores the performance data to the buffer \*/  
parse\_mml( bgmbuf, "#1f12f12f12a+2\>f4d+12d12c12a+2f4  
d+12d12c12a+2f4d+12d12d+12c2r6", 0 );  
bgm\_play( bgmbuf, p.c.) ); /\* BGM start playing(loop) \*/  
x=0; y=0;  
while( (k=key\_press\_check() )!= KEY\_START ){ /\* END by START button \*/  
switch (k) {  
case KEY\_RIGHT2:x+=1; break; /\* scroll by key input \*/  
case KEY\_DOWN2: y+=1; break;  
case KEY\_UP2: y-=1; break;  
}  
x+=1; /\* scroll to always move \*/  
screen\_set\_scroll(SCREEN2, x, y);  
sys\_wait(2); /\* Time delay \*/  
}  
sound\_close();  
sounddrv\_release();  
}

<a id="ws-web-sprite-sprite-html"></a>

### ws-web/sprite/sprite.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

sprite settings/display  
sprite settings/display  
The graphics that move around the screen, such as the character, shape, ball etc. in the game, is  
sprite. The sprite can be displayed up to 128 pieces.  
You can see up to 32 pieces at the same time on one line.  
If sprite is overlapping, the number is small.  
For Screen 1 all sprites are displayed before the screen. For Screen 2,  
You can specify priority for each sprite, and display it in front or back.  
In addition, the same window as screen 2 is available. Inside the window · Outside either  
Set whether to display with each sprite character.  
Designing characters like the figure below, and how to make this appear on the screen  
Design 1 character, convert to data.  
The included image conversion tool "bmpcnv" is different from RGB value (in this example, red)  
recognizes as a transparent color (color number 0).  
In this example, the color number 3, gray 2, white 1, red 0  
data is created.  
display\_control( DCM\_SCR1 \| DCM\_SPR );  
Specify the display of two screens and sprites.  
font\_set\_colordata(5, 4\*4, bmp\_witch);  
3. Tap the number of characters font and register.  
In this example, we have set characters fonts from "5" to "16".  
for(i=0;i\<16;i++)  
sprite\_set\_char(i,(i+5) \| 4\<\<9 \| CFM\_SPR\_UPPER);  
(bit 15) Vertical reverse display. Inverted in 1.  
(bit 14) Reversed sideways. Inverted in 1.  
(bit 13) Priority to Screen 2. Priority to screen 2 in 1.  
(bit 12) Clipping type. In the sprite window in 1  
View the outer part.  
(bit 9-11) sprite character color palette number.  
8~15 Character Color Palette Number for sprite  
from 8 to less value.  
(bit 0-8) Character number. Character number of 0-511.  
The following definitions are defined in disp.h.  
\#define CFM\_FLIP\_V 0x8000  
\#define CFM\_FLIP\_H 0x4000  
\#define CFM\_SPR\_UPPER 0x2000  
\#define CFM\_SPRWIN\_CLIP 0x1000  
4 Set the data to sprite. The information is set to 2 bytes (unsigned type).  
sprite\_set\_range( 0, 16 );  
Set the range of sprite numbers to display on the screen. In this example  
From 0, 16 sprite characters are available  
x=0; y=40;  
for ( i=0; i\<4; i++ ) {  
for ( j=0; j\<4; j++ ) {  
sprite\_set\_location( i\*4+j, x+j\*8, y+i\*8 );  
}  
}  
sprite\_set\_location( sprite number, horizontal position, vertical position);  
6Set the data to the screen where it is prepared.  
Display coordinates can be specified in one dot unit  
There is no function to display in a summary unlike the character. One of 8 x 8 dots  
It is displayed by specifying the position. In actual programming it is better to make a function.  
\#include \<sys/bios.h\>  
\#include "witch.h"  
unsigned witch\[4\*4\];  
void main()  
{  
int x,y,i,j;  
display\_control( DCM\_SCR1 \| DCM\_SPR );  
font\_set\_colordata(5, 4\*4, bmp\_witch);  
for(i=0;i\<16;i++)  
sprite\_set\_char(i,(i+5) \| 4\<\<9 \| CFM\_SPR\_UPPER);  
sprite\_set\_range( 0, 16 );  
x=10; y=40;  
for ( i=0; i\<4; i++ ) {  
for ( j=0; j\<4; j++ ) {  
sprite\_set\_location( i\*4+j, x+j\*8, y+i\*8 );  
}  
}  
key\_wait();  
}  
This is the case when you set the above description to program.  
The last "key\_wait();" will be pressed until the program is finished  
Wait. It is because the execution result can not be confirmed if it ends immediately.  
Sprite Transfer  
Move sprite. Like scrolling the screen, disappear from the screen and  
The reverse side is set and the display continues. The sprite display is a simple function.  
In the actual machine, the screen of the OS is displayed on screen 1 and the sprite is moved.  
\#include \<sys/bios.h\>  
\#include "witch.h"  
unsigned witch\[witch\_width \* witch\_height\];  
int sprite\_set(int, int, int, int, int);  
void main()  
{  
int x,y,i;;  
display\_control( DCM\_SCR1 \| DCM\_SPR );  
font\_set\_colordata(1, witch\_width \* witch\_height, bmp\_witch);  
for(i=0;i\<16;i++)  
sprite\_set\_char(i,(i+1) \| 4\<\<9 \| CFM\_SPR\_UPPER);  
sprite\_set\_range( 0, 16 );  
x=0; y=40;  
while(key\_press\_check()==0){  
sprite\_set(x, y, witch\_width, witch\_height, 0 );  
sys\_wait(1);  
x++;  
}  
}  
int sprite\_set(int x, int y, int width, int height, int no)  
{  
int i,j;  
for ( i=0; i\<height; i++ ) {  
for ( j=0; j\<width; j++ ) {  
sprite\_set\_location( no+i\*width+j, x+j\*8, y+i\*8 );  
}  
}  
}

<a id="ws-web-charrev-charrev-html"></a>

### ws-web/charrev/charrev.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Character inverted display (right, upper and lower)  
8×8 dot character inverted display  
This character (8×8 dots) is displayed vertically.  
\#include \<sys/bios.h\>  
unsigned char bmp\_m\[\] = {  
0x3C, 0x7E, 0x93, 0xDB, 0xFF, 0xFF, 0xFF, 0xDB  
};  
void main()  
{  
unsigned m\[\] = { 1 };  
font\_set\_monodata(2, 1, bmp\_m);  
m\[0\] = m\[0\] \| 0x8000 ;  
screen\_set\_char(SCREEN2, 1, 1, 1 , 1 , m);  
key\_wait();  
}  
in disp.h  
\#define CFM\_FLIP\_V 0x8000  
\#define CFM\_FLIP\_H 0x4000  
because it is proclaimed like  
m\[0\] = m\[0\]\[0\] \_ 0x8000; part is  
m\[0\] = m\[0\] \| CFM\_FLIP\_V ;  
can be described.  
In the case of horizontal reversing  
m\[0\] = m\[0\] \| CFM\_FLIP\_H ;  
tonarimasu  .  
Large character (8×8 or more) flip display  
This character (32×32 dots) is flipped.  
\#include \<sys/bios.h\>  
\#include "witch.h"  
unsigned witch\[\]={ /\* For normal display \*/  
1, 2, 3, 4,  
5, 6, 7, 8,  
9,10,11,12,  
13,14,15,16  
};  
unsigned witch\_R\[\]={ /\* for left and right inverted display \*/  
4, 3, 2, 1,  
8, 7, 6, 5,  
12,11,10, 9,  
16,15,14,13  
};  
unsigned witch\_U\[\]={ /\* For upper and lower reverse display \*/  
13,14,15,16,  
9,10,11,12,  
5, 6, 7, 8,  
1, 2, 3, 4,  
};  
void main()  
{  
int i;  
font\_set\_monodata(1, 4\*4, bmp\_witch);  
screen\_set\_char(SCREEN2, 0, 0, 4, witch ); /\* Normal display \*/  
for(i=0;i\<16;i++)  
witch\_R\[i\] \|= CFM\_FLIP\_H;  
screen\_set\_char(SCREEN2, 5, 0, 4, 4, witch\_R); /\* Left/right invert \*/  
for(i=0;i\<16;i++)  
witch\_U\[i\] \|= CFM\_FLIP\_V;  
screen\_set\_char(SCREEN2, 10, 0, 4, 4 )  
key\_wait();  
}  
Display position of each character (8 x 8 dots)  
You can also ask, but it is easier to understand like this example  
baai moarimasu  .  
As shown in the following example, set the character sequence as a two-dimensional array,  
It can also be flipped by 0~2 parameters.  
\#include \<sys/bios.h\>  
\#include "witch.h"  
unsigned witch\[\]\[16\]={  
{1, 2, 3, 4, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16},  
{4, 3, 2, 1, 8, 7, 6, 12, 11, 10, 9, 16, 15, 14, 13},  
{13,14,15,16,9,10,11,12, 5, 6, 7, 8, 2, 3, 4} /\* For upper and lower reverse \*/  
};  
void main()  
{  
int i;  
font\_set\_monodata(1, 4\*4, bmp\_witch);  
for(i=0;i\<16;i++)  
witch\[1\]\[i\] \|= CFM\_FLIP\_H; /\* Left and Right Inverted \*/  
for(i=0;i\<16;i++)  
witch\[2\]\[i\] \|= CFM\_FLIP\_V; /\* Up/down setting \*/  
screen\_set\_char(SCREEN2, 0, 0, 4, witch\[0\] ); /\* Normal \*/  
screen\_set\_char(SCREEN2, 5, 0, 4, 4, witch\[1\] ); /\* Left/right invert \*/  
screen\_set\_char(SCREEN2, 10, 0, 4, 4 ) ); /\* Up/down flip \*/  
key\_wait();  
}

<a id="ws-web-colchar-colchar-html"></a>

### ws-web/colchar/colchar.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Color Character Font  
LCD and Pallet  
The LCD panel of WonderSwan (mono-n type) has a 16-storey expression in mono-n, but there is a limit that only the 8-storey tone can be displayed simultaneously. This 8th floor is called "LCD color map".  
It is best to re-set this by using the image data, but it is quite difficult to select the color you need.  
This page uses the standard settings.  
In programming, these data can be expressed as "color" for mono-number data of 2 black and white values.  
Character Color Palette (Initial)  
In addition, in the 8th floor tone that can be colored simultaneously on this panel, you can set the character font to one.  
The 4th floor is only. You must choose the color from 16 to 8, 8 to 4, and it is difficult for beginners.  
The combination of the 4th floor tone is called "character color palette", from 0 to 15  
16 different settings  
Each pallet number is set to a combination like a figure.  
In addition, the color number is used instead of using the LCD color number (0 to 7 ounces) for the color character font data setting (color of each dot).  
Thus, the same character font can also change the palette, which can change the color of the display.  
Pallet No. 0  
Pallet No.10  
Color Character ( mono-nine, 4th floor)

<a id="ws-web-chardisp-chardisp-html"></a>

### ws-web/chardisp/chardisp.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Display to the screen of the character  
mono-series character display  
The program to display this character is as follows.  
Please refer to the description of the character font for detailed explanation.  
\#include \<sys/bios.h\>  
\#include "witch.h" /\* omitted size is 4 times the character \*/  
unsigned witch\[\] = {  
1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16  
};  
void main()  
{  
font\_set\_monodata(1, 4\*4, bmp\_witch); /\* Character font registration \*/  
screen\_set\_char(SCREEN2, 0, 0, 4, witch); /\* Display to screen2 \*/  
key\_wait();  
}  
To make the program easier, the overlapping is displayed in the upper "screen 2".  
Display of color character ( mono-nine)  
The program to display this color character (mono-nine) is as follows.  
.  
\#include \<sys/bios.h\>  
\#include "smile.h" /\* generated by Bmpcnv \*/  
unsigned smile\[\] = {  
1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16  
};  
void main()  
{  
font\_set\_colordata(1, 4\*4, bmp\_smile); /\* Register color data \*/  
screen\_set\_char(SCREEN2, 2, 2, 4 , 4 , smile);  
key\_wait();  
}  
Differences between black and white 2  
font\_set\_monodata  
↓  
font\_set\_colordata  
only part of.  
Shows a few characters  
Displays a number of characters in this block (mono-nine).  
\#include  
\#include "block.h"  
unsigned block\[\] = {1,2,3,4};  
void main()  
{  
int i;  
font\_set\_colordata(1, 2\*2, bmp\_block);  
for(i=0;i\<28;i+=2)  
screen\_set\_char(SCREEN2, i,16, 2 , 2 , block);  
for(i=0;i\<18;i+=2)  
screen\_set\_char(SCREEN2, 0, i, 2 , 2 , block);  
key\_wait();  
}

<a id="ws-web-kaihatu-ws-kaihatu-html"></a>

### ws-web/kaihatu/ws-kaihatu.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

"WonderWitch Launcher(WWL)"  
WonderWitch is a new kind of techno? command line base. Manuals are also described in the method, but it is not good to work efficiency. While many people try to improve these environments are made of integrated development, because the simplest thing is slight as possible, I make and use simple runch type things myself.  
Editor, compiler, falconvert, emulator, continuous work with transfer to real machine, or can be performed alone. The following applications are assigned to the button in the initial state.  
Editor Notepad Changeable to any editor  
Compiler  
File Conversion WWitch LSIC  
Fixed with mkfent.exe current radar with WWitch  
Mir-Mage  
(by Tomoyuki 'ZRY' )  
It is possible to re-send.  
Real-time transfer · Run wwPut  
(GAE/N.Ikeno) Fixed in current sampling  
It is possible to re-send.  
◆ Installation  
Download WWL(ver0.7)(213KB)  
\* Please decompress to C:\\WWitch.  
Download the sample program at once (89KB)  
(Please decompress to myprog folder. Each sample will create a folder)  
WonderWitch will install the folder as follows.  
Download and unzip the compressed file above in this C:\\WWitch folder, and then, the tool group used for program development  
Create a "Tools" folder to store, and expand it as follows.  
Also, create the folder "Myprog" for the development program source.  
C:\\  
├ WWitch Installation folder  
├- bin Tools, Commands  
├- bin16 16bit edition Tool, Command  
├- include file  
├- lib library, startup routine  
├─ lsic86ww LSI C-86 for WonderWitch  
├- fbin backup OS binary  
├- il extension indirect library  
├- doc online manual, documentation  
Sample Program  
├- src tool source program  
├- contrib  
\|  
├- Tools  
\| \|  
├- wwl WonderWitch Launcher  
exe launcher \[wwl.exe\]  
\_ wwl.ini WWL configuration file  
\|  
├- MMage033 Emulator Mir.Mage folder  
├- wwput to real machine · Folder for execution wwput  
├- bmpcnv2 BMPCNV folder for easy program to run on Win  
├- sndcnv2 folder for simple program to run the included SNDCNV on Win  
└- Myprog Development Program Source folder  
\|  
hello sample program hello  
\* To display 2byte characters in the emulator "Mir  
Erisa fonts are required separately. For more information, please see Mir.Mage documentation.  
◆ How to use  
When you execute "wwl.exe" created in the wwl folder, the screen like left will start.  
Select from the list box when using a project already exists (program source),  
When creating a new file, enter "E-number: 8 characters or less" in the text box.  
Click OK button.  
The project does not create a special configuration file,  
Simply create a folder in the "Myprog" folder of its name.  
This is the file of the necessary image files and header files.  
If the project is specified, the launcher will appear in the title bar (project name).  
Button is "Editor" "compile · convert" "emulator" "transfer to real machine · execute" from left side  
can be executed. If no errors are made in compilation, the emulator or transfer is executed continuously,  
Messages are sent to the message window.  
Menu  
File menu  
1) New project Set new project.  
2) Open a project Open an already existing project  
3) Edit the transfer settings file to set the transfer time to the actual machine. Open the file with the registered editor.  
4) Exit WWL.  
The ap location that started from the launcher does not end.  
"Settings" menu  
1) Button startup file Set the application to assign to each button.  
Editor, you can set up from 1 to 3 users.  
Set the character to display in the button.  
Parameters cannot be added in this version. (Only startup)  
2)Coordination executing Sets the behavior to do after compilation.  
3) Display Sets the message window and other display.  
Launch the tool that comes with WonderWitch in the "Attachment Tool" menu.  
Each tool is to work on Windows, and is to be a simple app.  
1) Fal format converter No settings in current version  
2) Bitmap converting tool Call BMPCNV.  
3) Call SNDCNV to perform data conversion tool. (Only Wave file in current zip code)  
4) Start TransMagic.  
5) Open DOS console DOS window.  
Help Menu  
1)WW manual c:\\WWitch\\doc will open the manual in your browser.  
◆ Other information  
Wonder Wicth Launcher is free software.

<a id="ws-web-kaihatu-wwl07-tools-wwput-wwput-txt"></a>

### ws-web/kaihatu/wwl07/Tools/wwput/wwPut.txt

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

A Beginner's Guide to WonderWitch  /  wwPut.txt  
English reference translation  /  WWGP 2002-40

WonderWitch File Transfer Tool  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"wwPut"  
&nbsp;&nbsp;GAE/N.Ikeno 2000-2001

■ wwPut

WonderWitch comes with a file transfer application called TransMagic, but it is a slender that launched Ichiichi to send files, I think many people want to transfer with command line. I created wwPut. Also, there is also a function to run automatically after transfer.

• How to use

\>wwputw \[-x\] \[Reporter...\] \[/Reporter\]

-x Run after transfer.  
-d Run de-frag before transfer.  
In WonderWitch filesystem, the area is that even if you delete the file  
Because it is not recycled, you should do it sometimes de-fraged.  
De-Fragg time takes a lot of time to transfer files.  
-r Delete files.  
-# Debug mode. Tap the log.  
Source Specify the source file name.  
Specify the destination. Always start from /.

The string starting with '/' will be determined as the destination. The two below will be the same result.

&nbsp;&nbsp;wwputw c:\\a.txt /rom0  
&nbsp;&nbsp;wwputw /rom0 c:\\a.txt

Also, when running  
-d option if the Ctrl key has been pressed  
-x option if the static key is pressed  
is added.

• Port and speed setting

No port and speed settings. TransMagic settings are read and used from the registry, please set them in TransMagic beforehand.

If you want to use wwPut in an environment not installed TransMagic, double-click on the included transmagic\_registory.reg. The information required for the registry is saved. If you want to change the COM port, edit the contents of transmagic\_registory.reg with the text editor and install it, or rewrite the registry that corresponds to the registry editor.

• Convenient usage

command line The person who is a command line should copy it to the path.

If you like a mouse, make a shortcut to the "SendTo" directory, it might be useful because you can transfer files from anywhere on the command line to WonderWitch at any time.

Also, when related to the file extension.fx, please note that the file cannot be transferred correctly if the file is not enclosed with double quotation. (e.g.\>"c:\\windows\\wputw.exe" "%1") \[wwputw.exe\]

• Error handling

I have a pretty good addition error handling. Even if you fail it may not be error.

• Transfer of files with automatic conversion

The file name after the transfer is the file name managed by OS (Windows). If the actual file is "ABC.txt", ""\>wwPut abc.txt", the file name after the transfer is "AFC.txt". (This sentence is considered to be the case-sensitive difference). In FreyaOS, you should be aware of the application that handles files because the file name is case-sensitive.

• Resource value when auto-converting

If the file extension is not.fr in ML, the -1 is set to be reasonable, so such processing is expected.

• Reprinting / Re-Distribution

wwPut package is reprintable. wwPut package is a set of (1) wwputw.exe, (2) wwPUT.txt. You can compress with lha or zip, or distribute it with your created application.  
If you are recording in books, please contact us.

• Author contact

Please contact ww@nikeno.net for any questions or comments.

&nbsp;&nbsp;http://nikeno.net/

• History

0.00  00/07/15  
· Create  
0.01  00/07/16  
· Add -x option  
0.02  00/07/18  
· De-de-de-fraged after file removal  
· Change the file name registered in the OS of the file name when converting and transferring  
· Change the mode setting from RWM to RW with default conversion.  
0.03  00/07/18  
· Fixed de-frag was not working well  
· Supports transferring multiple files  
- When the static key is pressed at startup, the -x option is executed.  
· When Ctrl is pressed when startup, the -d option is executed.  
0.04  00/08/03  
· Resolved problems that do not work on PC-98x1 system (laughs by Mr. Hironori)  
0.05  ??/??/??  
· Change timeout value because timeout is easy to come (?)  
0.06  01/04/25  
· Change the resource value setting method when converting files  
· Don't make the window active when it starts  
· Fixed a problem that focus will be undefined at the end (Win2k)  
0.07  01/05/23  
· Make de-faffining run before transferring  
· If the cause of the transfer error is insufficient, de-fan is executed (probably)  
· Allows the -r option to delete files  
· -# Publish options

<a id="ws-web-kaihatu-wwl07-tools-mmage033-copying-txt"></a>

### ws-web/kaihatu/wwl07/Tools/MMage033/COPYING.txt

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

A Beginner's Guide to WonderWitch  /  COPYING.txt  
English reference translation  /  WWGP 2002-40

GNU GENERAL PUBLIC LICENSE  
		       Version 2, June 1991

&nbsp;Copyright (C) 1989, 1991 Free Software Foundation, Inc.  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;59 Temple Place, Suite 330, Boston, MA  02111-1307  USA  
&nbsp;Everyone is permitted to copy and distribute verbatim copies  
&nbsp;of this license document, but changing it is not allowed.

			    Preamble

&nbsp;&nbsp;The licenses for most software are designed to take away your  
freedom to share and change it.  By contrast, the GNU General Public  
License is intended to guarantee your freedom to share and change free  
software--to make sure the software is free for all its users.  This  
General Public License applies to most of the Free Software  
Foundation's software and to any other program whose authors commit to  
using it.  (Some other Free Software Foundation software is covered by  
the GNU Library General Public License instead.)  You can apply it to  
your programs, too.

&nbsp;&nbsp;When we speak of free software, we are referring to freedom, not  
price.  Our General Public Licenses are designed to make sure that you  
have the freedom to distribute copies of free software (and charge for  
this service if you wish), that you receive source code or can get it  
if you want it, that you can change the software or use pieces of it  
in new free programs; and that you know you can do these things.

&nbsp;&nbsp;To protect your rights, we need to make restrictions that forbid  
anyone to deny you these rights or to ask you to surrender the rights.  
These restrictions translate to certain responsibilities for you if you  
distribute copies of the software, or if you modify it.

&nbsp;&nbsp;For example, if you distribute copies of such a program, whether  
gratis or for a fee, you must give the recipients all the rights that  
you have.  You must make sure that they, too, receive or can get the  
source code.  And you must show them these terms so they know their  
rights.

&nbsp;&nbsp;We protect your rights with two steps: (1) copyright the software, and  
(2) offer you this license which gives you legal permission to copy,  
distribute and/or modify the software.

&nbsp;&nbsp;Also, for each author's protection and ours, we want to make certain  
that everyone understands that there is no warranty for this free  
software.  If the software is modified by someone else and passed on, we  
want its recipients to know that what they have is not the original, so  
that any problems introduced by others will not reflect on the original  
authors' reputations.

&nbsp;&nbsp;Finally, any free program is threatened constantly by software  
patents.  We wish to avoid the danger that redistributors of a free  
program will individually obtain patent licenses, in effect making the  
program proprietary.  To prevent this, we have made it clear that any  
patent must be licensed for everyone's free use or not licensed at all.

&nbsp;&nbsp;The precise terms and conditions for copying, distribution and  
modification follow.

		    GNU GENERAL PUBLIC LICENSE  
&nbsp;&nbsp;&nbsp;TERMS AND CONDITIONS FOR COPYING, DISTRIBUTION AND MODIFICATION

&nbsp;&nbsp;0. This License applies to any program or other work which contains  
a notice placed by the copyright holder saying it may be distributed  
under the terms of this General Public License.  The "Program", below,  
refers to any such program or work, and a "work based on the Program"  
means either the Program or any derivative work under copyright law:  
that is to say, a work containing the Program or a portion of it,  
either verbatim or with modifications and/or translated into another  
language.  (Hereinafter, translation is included without limitation in  
the term "modification".)  Each licensee is addressed as "you".

Activities other than copying, distribution and modification are not  
covered by this License; they are outside its scope.  The act of  
running the Program is not restricted, and the output from the Program  
is covered only if its contents constitute a work based on the  
Program (independent of having been made by running the Program).  
Whether that is true depends on what the Program does.

&nbsp;&nbsp;1. You may copy and distribute verbatim copies of the Program's  
source code as you receive it, in any medium, provided that you  
conspicuously and appropriately publish on each copy an appropriate  
copyright notice and disclaimer of warranty; keep intact all the  
notices that refer to this License and to the absence of any warranty;  
and give any other recipients of the Program a copy of this License  
along with the Program.

You may charge a fee for the physical act of transferring a copy, and  
you may at your option offer warranty protection in exchange for a fee.

&nbsp;&nbsp;2. You may modify your copy or copies of the Program or any portion  
of it, thus forming a work based on the Program, and copy and  
distribute such modifications or work under the terms of Section 1  
above, provided that you also meet all of these conditions:

&nbsp;&nbsp;&nbsp;&nbsp;a) You must cause the modified files to carry prominent notices  
&nbsp;&nbsp;&nbsp;&nbsp;stating that you changed the files and the date of any change.

&nbsp;&nbsp;&nbsp;&nbsp;b) You must cause any work that you distribute or publish, that in  
&nbsp;&nbsp;&nbsp;&nbsp;whole or in part contains or is derived from the Program or any  
&nbsp;&nbsp;&nbsp;&nbsp;part thereof, to be licensed as a whole at no charge to all third  
&nbsp;&nbsp;&nbsp;&nbsp;parties under the terms of this License.

&nbsp;&nbsp;&nbsp;&nbsp;c) If the modified program normally reads commands interactively  
&nbsp;&nbsp;&nbsp;&nbsp;when run, you must cause it, when started running for such  
&nbsp;&nbsp;&nbsp;&nbsp;interactive use in the most ordinary way, to print or display an  
&nbsp;&nbsp;&nbsp;&nbsp;announcement including an appropriate copyright notice and a  
&nbsp;&nbsp;&nbsp;&nbsp;notice that there is no warranty (or else, saying that you provide  
&nbsp;&nbsp;&nbsp;&nbsp;a warranty) and that users may redistribute the program under  
&nbsp;&nbsp;&nbsp;&nbsp;these conditions, and telling the user how to view a copy of this  
&nbsp;&nbsp;&nbsp;&nbsp;License.  (Exception: if the Program itself is interactive but  
&nbsp;&nbsp;&nbsp;&nbsp;does not normally print such an announcement, your work based on  
&nbsp;&nbsp;&nbsp;&nbsp;the Program is not required to print an announcement.)

These requirements apply to the modified work as a whole.  If  
identifiable sections of that work are not derived from the Program,  
and can be reasonably considered independent and separate works in  
themselves, then this License, and its terms, do not apply to those  
sections when you distribute them as separate works.  But when you  
distribute the same sections as part of a whole which is a work based  
on the Program, the distribution of the whole must be on the terms of  
this License, whose permissions for other licensees extend to the  
entire whole, and thus to each and every part regardless of who wrote it.

Thus, it is not the intent of this section to claim rights or contest  
your rights to work written entirely by you; rather, the intent is to  
exercise the right to control the distribution of derivative or  
collective works based on the Program.

In addition, mere aggregation of another work not based on the Program  
with the Program (or with a work based on the Program) on a volume of  
a storage or distribution medium does not bring the other work under  
the scope of this License.

&nbsp;&nbsp;3. You may copy and distribute the Program (or a work based on it,  
under Section 2) in object code or executable form under the terms of  
Sections 1 and 2 above provided that you also do one of the following:

&nbsp;&nbsp;&nbsp;&nbsp;a) Accompany it with the complete corresponding machine-readable  
&nbsp;&nbsp;&nbsp;&nbsp;source code, which must be distributed under the terms of Sections  
&nbsp;&nbsp;&nbsp;&nbsp;1 and 2 above on a medium customarily used for software interchange; or,

&nbsp;&nbsp;&nbsp;&nbsp;b) Accompany it with a written offer, valid for at least three  
&nbsp;&nbsp;&nbsp;&nbsp;years, to give any third party, for a charge no more than your  
&nbsp;&nbsp;&nbsp;&nbsp;cost of physically performing source distribution, a complete  
&nbsp;&nbsp;&nbsp;&nbsp;machine-readable copy of the corresponding source code, to be  
&nbsp;&nbsp;&nbsp;&nbsp;distributed under the terms of Sections 1 and 2 above on a medium  
&nbsp;&nbsp;&nbsp;&nbsp;customarily used for software interchange; or,

&nbsp;&nbsp;&nbsp;&nbsp;c) Accompany it with the information you received as to the offer  
&nbsp;&nbsp;&nbsp;&nbsp;to distribute corresponding source code.  (This alternative is  
&nbsp;&nbsp;&nbsp;&nbsp;allowed only for noncommercial distribution and only if you  
&nbsp;&nbsp;&nbsp;&nbsp;received the program in object code or executable form with such  
&nbsp;&nbsp;&nbsp;&nbsp;an offer, in accord with Subsection b above.)

The source code for a work means the preferred form of the work for  
making modifications to it.  For an executable work, complete source  
code means all the source code for all modules it contains, plus any  
associated interface definition files, plus the scripts used to  
control compilation and installation of the executable.  However, as a  
special exception, the source code distributed need not include  
anything that is normally distributed (in either source or binary  
form) with the major components (compiler, kernel, and so on) of the  
operating system on which the executable runs, unless that component  
itself accompanies the executable.

If distribution of executable or object code is made by offering  
access to copy from a designated place, then offering equivalent  
access to copy the source code from the same place counts as  
distribution of the source code, even though third parties are not  
compelled to copy the source along with the object code.

&nbsp;&nbsp;4. You may not copy, modify, sublicense, or distribute the Program  
except as expressly provided under this License.  Any attempt  
otherwise to copy, modify, sublicense or distribute the Program is  
void, and will automatically terminate your rights under this License.  
However, parties who have received copies, or rights, from you under  
this License will not have their licenses terminated so long as such  
parties remain in full compliance.

&nbsp;&nbsp;5. You are not required to accept this License, since you have not  
signed it.  However, nothing else grants you permission to modify or  
distribute the Program or its derivative works.  These actions are  
prohibited by law if you do not accept this License.  Therefore, by  
modifying or distributing the Program (or any work based on the  
Program), you indicate your acceptance of this License to do so, and  
all its terms and conditions for copying, distributing or modifying  
the Program or works based on it.

&nbsp;&nbsp;6. Each time you redistribute the Program (or any work based on the  
Program), the recipient automatically receives a license from the  
original licensor to copy, distribute or modify the Program subject to  
these terms and conditions.  You may not impose any further  
restrictions on the recipients' exercise of the rights granted herein.  
You are not responsible for enforcing compliance by third parties to  
this License.

&nbsp;&nbsp;7. If, as a consequence of a court judgment or allegation of patent  
infringement or for any other reason (not limited to patent issues),  
conditions are imposed on you (whether by court order, agreement or  
otherwise) that contradict the conditions of this License, they do not  
excuse you from the conditions of this License.  If you cannot  
distribute so as to satisfy simultaneously your obligations under this  
License and any other pertinent obligations, then as a consequence you  
may not distribute the Program at all.  For example, if a patent  
license would not permit royalty-free redistribution of the Program by  
all those who receive copies directly or indirectly through you, then  
the only way you could satisfy both it and this License would be to  
refrain entirely from distribution of the Program.

If any portion of this section is held invalid or unenforceable under  
any particular circumstance, the balance of the section is intended to  
apply and the section as a whole is intended to apply in other  
circumstances.

It is not the purpose of this section to induce you to infringe any  
patents or other property right claims or to contest validity of any  
such claims; this section has the sole purpose of protecting the  
integrity of the free software distribution system, which is  
implemented by public license practices.  Many people have made  
generous contributions to the wide range of software distributed  
through that system in reliance on consistent application of that  
system; it is up to the author/donor to decide if he or she is willing  
to distribute software through any other system and a licensee cannot  
impose that choice.

This section is intended to make thoroughly clear what is believed to  
be a consequence of the rest of this License.

&nbsp;&nbsp;8. If the distribution and/or use of the Program is restricted in  
certain countries either by patents or by copyrighted interfaces, the  
original copyright holder who places the Program under this License  
may add an explicit geographical distribution limitation excluding  
those countries, so that distribution is permitted only in or among  
countries not thus excluded.  In such case, this License incorporates  
the limitation as if written in the body of this License.

&nbsp;&nbsp;9. The Free Software Foundation may publish revised and/or new versions  
of the General Public License from time to time.  Such new versions will  
be similar in spirit to the present version, but may differ in detail to  
address new problems or concerns.

Each version is given a distinguishing version number.  If the Program  
specifies a version number of this License which applies to it and "any  
later version", you have the option of following the terms and conditions  
either of that version or of any later version published by the Free  
Software Foundation.  If the Program does not specify a version number of  
this License, you may choose any version ever published by the Free Software  
Foundation.

&nbsp;&nbsp;10. If you wish to incorporate parts of the Program into other free  
programs whose distribution conditions are different, write to the author  
to ask for permission.  For software which is copyrighted by the Free  
Software Foundation, write to the Free Software Foundation; we sometimes  
make exceptions for this.  Our decision will be guided by the two goals  
of preserving the free status of all derivatives of our free software and  
of promoting the sharing and reuse of software generally.

			    NO WARRANTY

&nbsp;&nbsp;11. BECAUSE THE PROGRAM IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY  
FOR THE PROGRAM, TO THE EXTENT PERMITTED BY APPLICABLE LAW.  EXCEPT WHEN  
OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES  
PROVIDE THE PROGRAM "AS IS" WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED  
OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF  
MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE.  THE ENTIRE RISK AS  
TO THE QUALITY AND PERFORMANCE OF THE PROGRAM IS WITH YOU.  SHOULD THE  
PROGRAM PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING,  
REPAIR OR CORRECTION.

&nbsp;&nbsp;12. IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING  
WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR  
REDISTRIBUTE THE PROGRAM AS PERMITTED ABOVE, BE LIABLE TO YOU FOR DAMAGES,  
INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL OR CONSEQUENTIAL DAMAGES ARISING  
OUT OF THE USE OR INABILITY TO USE THE PROGRAM (INCLUDING BUT NOT LIMITED  
TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY  
YOU OR THIRD PARTIES OR A FAILURE OF THE PROGRAM TO OPERATE WITH ANY OTHER  
PROGRAMS), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE  
POSSIBILITY OF SUCH DAMAGES.

		     END OF TERMS AND CONDITIONS

	    How to Apply These Terms to Your New Programs

&nbsp;&nbsp;If you develop a new program, and you want it to be of the greatest  
possible use to the public, the best way to achieve this is to make it  
free software which everyone can redistribute and change under these terms.

&nbsp;&nbsp;To do so, attach the following notices to the program.  It is safest  
to attach them to the start of each source file to most effectively  
convey the exclusion of warranty; and each file should have at least  
the "copyright" line and a pointer to where the full notice is found.

&nbsp;&nbsp;&nbsp;&nbsp;\<one line to give the program's name and a brief idea of what it does.\>  
&nbsp;&nbsp;&nbsp;&nbsp;Copyright (C) \<year\>  \<name of author\>

&nbsp;&nbsp;&nbsp;&nbsp;This program is free software; you can redistribute it and/or modify  
&nbsp;&nbsp;&nbsp;&nbsp;it under the terms of the GNU General Public License as published by  
&nbsp;&nbsp;&nbsp;&nbsp;the Free Software Foundation; either version 2 of the License, or  
&nbsp;&nbsp;&nbsp;&nbsp;(at your option) any later version.

&nbsp;&nbsp;&nbsp;&nbsp;This program is distributed in the hope that it will be useful,  
&nbsp;&nbsp;&nbsp;&nbsp;but WITHOUT ANY WARRANTY; without even the implied warranty of  
&nbsp;&nbsp;&nbsp;&nbsp;MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the  
&nbsp;&nbsp;&nbsp;&nbsp;GNU General Public License for more details.

&nbsp;&nbsp;&nbsp;&nbsp;You should have received a copy of the GNU General Public License  
&nbsp;&nbsp;&nbsp;&nbsp;along with this program; if not, write to the Free Software  
&nbsp;&nbsp;&nbsp;&nbsp;Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA  02111-1307  USA

Also add information on how to contact you by electronic and paper mail.

If the program is interactive, make it output a short notice like this  
when it starts in an interactive mode:

&nbsp;&nbsp;&nbsp;&nbsp;Gnomovision version 69, Copyright (C) year  name of author  
&nbsp;&nbsp;&nbsp;&nbsp;Gnomovision comes with ABSOLUTELY NO WARRANTY; for details type \`show w'.  
&nbsp;&nbsp;&nbsp;&nbsp;This is free software, and you are welcome to redistribute it  
&nbsp;&nbsp;&nbsp;&nbsp;under certain conditions; type \`show c' for details.

The hypothetical commands \`show w' and \`show c' should show the appropriate  
parts of the General Public License.  Of course, the commands you use may  
be called something other than \`show w' and \`show c'; they could even be  
mouse-clicks or menu items--whatever suits your program.

You should also get your employer (if you work as a programmer) or your  
school, if any, to sign a "copyright disclaimer" for the program, if  
necessary.  Here is a sample; alter the names:

&nbsp;&nbsp;Yoyodyne, Inc., hereby disclaims all copyright interest in the program  
&nbsp;&nbsp;\`Gnomovision' (which makes passes at compilers) written by James Hacker.

&nbsp;&nbsp;\<signature of Ty Coon\>, 1 April 1989  
&nbsp;&nbsp;Ty Coon, President of Vice

This General Public License does not permit incorporating your program into  
proprietary programs.  If your program is a subroutine library, you may  
consider it more useful to permit linking proprietary applications with the  
library.  If this is what you want to do, use the GNU Library General  
Public License instead of this License.

---

[← WWGP catalogue](../README.md)
