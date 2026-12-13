# LifeGame for WonderWitch

**WonderWitch Grand Prix 2001, entry No. 37**

hiro-s@wa2.so-net.ne.jp

> Explore a cellular automaton on a scrolling grid. Move the cursor with X1 through X4.

*Open · 1 FX*

## Download from Qute (original archive)

- [lifegame\_rel1.lzh](http://wwgp.qute.co.jp/2001/entry/00037/lifegame_rel1.lzh) — Original package · 13.3 KiB

### Individual WonderWitch files (1)

A single FX file may need other resources. The original package keeps the files together.

- [lifegame\_rel1/lifegame/lifegame.fx](http://wwgp.qute.co.jp/2001/entry/00037/lifegame_rel1/lifegame/lifegame.fx) — FX · 7.9 KiB

### More from Qute (1)

- [lifegame\_rel1/lifegame/readme.txt](http://wwgp.qute.co.jp/2001/entry/00037/lifegame_rel1/lifegame/readme.txt) — Original document · 4.0 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| lifegame\_rel1.lzh | `63b709925843314a5dbea5714e52a8c6971cbbc941b9b8484cdcc11efbb612e3` |
| lifegame.fx | `76ae6817f530a1ee645baa261231736aa49835afa769635cbc7d6b2f9e3cc9ad` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part A](http://wwgp.qute.co.jp/2001/entry2001a.zip)

## English reading copies

- [lifegame\_rel1/lifegame/readme.txt](#lifegame-rel1-lifegame-readme-txt)

<a id="lifegame-rel1-lifegame-readme-txt"></a>

### lifegame\_rel1/lifegame/readme.txt

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00037/lifegame_rel1/lifegame/readme.txt) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

LifeGame for WonderWitch  /  readme.txt  
English reference translation  /  WWGP 2001-37

\<Title\>

LifeGame for WonderWitch

\<About the author\>

&nbsp;&nbsp;hiro-s@wa2.so-net.ne.jp

\<How to use\>

(1) Transfer lifegame.fx to WonderWitch and start from the launcher.

(2) The title screen will be displayed.

Start playing with the START key. Return to the shell with the A or B key.

(3) When you start the game, you will see the main menu.

GAME Game Start  
Enter EDIT Eddit Mode  
Save the SAVE board to the file  
Load the board surface from the LOAD file  
Back to EXIT Title screen

Select the item with the X1/X3 key, and then decide with the A key.

(4) When you select "GAME"

We will update the board surface according to the rules of the famous life game (\*1).

The board on the screen is only 28×17 characters, but in fact  
The board surface is the vertical 5×5 screen, i.e. 140×85 characters.

The current state is displayed at the bottom line of the screen.

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;\[X:056 Y:034\] S:101  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;↑    ↑     ↑  
\| \| Current Generation  
\| Display screen Y coordinate  
Display screen X coordinate

The following keys are available in the game:

X1~ X4 button Move the display screen to the upper and lower right (per character)  
Y1~ Y4 button Move the display screen to the upper and lower right (one screen unit)  
A button Returns the display screen to the center (X:056 Y:034)  
START/ B button main menu

When the organism is no longer one on the board, or, there is no change at all  
The game will be over.  
It is often caused by repeating the same change with the period with the board surface  
However, this game does not check the game over.  
In this case, please press START/B to stop the game.

(5) When "EDIT" is selected

The following edit menu will appear.

Enter EDIT Eddit Mode  
CLS Clear Board  
DEMO Sets Famous Pentominopatin  
Return to main menu

The following keys can be used in the edit mode.

X1~ X4 button Move the cursor up and down to right (scroll at the end of the screen)  
Y1~ Y4 button Move the display screen to the upper and lower right (one screen unit)  
A button Place or turn off the life on the board  
START/ B button Displays the edit menu

(6) When "SAVE" is selected

save the current board with the file name /ram0/lifegame.scr.  
even if the file already exists, because it overwrites without checking,  
Please note.

(7) Select "LOAD"

/ram0/lifegame.scr Load board data from the file.  
At this time, since the board surface data before loading is deleted without confirmation,  
Please note.

(\*1) Martin Gardner to the American Journal of the Year in 1970  
Intro to life games, a classic computatic game that was once a year of great fashion.

See the source for rules. (^\_^;)

\<System requirements\>

Supported hardware WonderSwan ( mono) Color machine can be operated.

OS version Operation check was done in the following environment.

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;WonderWitch 1.0.1  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;FreyaOS     1.0.3  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;FreyaBIOS   1.0.0  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Meg         1.0.3

\<Concept\>

text screen only. (^\_^;)

\<Highlights\>

I coding it, so the program is quite a bit.  
Especially the key input processing is not always appealing point.

\<Technical notes\>

The virtual screen is 140×85  
So, simply char arrays are bound to 11900byte. That’s why  
The virtual screen was set to 1bit array.  
SAVE/LOAD can be read and write 1bit array as it is  
I was (I was not able to do it)

First, the access processing of 1bit array with care for processing speed is to macro using table  
but, check the processing time with the TICK counter, in the virtual screen update processing  
I think it is about 0.5sec/1 generation..  
I'm still

This is LSI C-86 Ver. 3.5 for WonderWitch.

Thank you for your cooperation.  
01/01/27 hiro-s

---

[← WWGP catalogue](../README.md)
