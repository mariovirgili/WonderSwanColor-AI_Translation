# To School at Mach Speed!

**WonderWitch Grand Prix 2002, entry No. 51**

Norio Shimizu · Action

> Race to school through a course built around one essential action, dodging.

*Games · 1 FX*

## Download from Qute (original archive)

- [mahha.lzh](http://wwgp.qute.co.jp/2002/entry/00051/mahha.lzh) — Original package · 132.3 KiB

### Individual WonderWitch files (1)

A single FX file may need other resources. The original package keeps the files together.

- [mahha/Executables/040.fx](http://wwgp.qute.co.jp/2002/entry/00051/mahha/%8E%C0%8Ds%8C%60%8E%AE%83t%83%40%83C%83%8B/040.fx) — FX · 63.4 KiB

### More from Qute (1)

- [mahha/READEME.txt](http://wwgp.qute.co.jp/2002/entry/00051/mahha/READEME.txt) — Original document · 2.5 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| mahha.lzh | `a13aae54a7bb3acf0bbc3fd65826229decb6e53ebbc3970ea8d5e4c4fd1f33c5` |
| 040.fx | `cf2aba537befcfc2d0c5f65d0e7195797faf0fd210d9cee014bd0a943bf1cf3f` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2002/allworks.htm)
- [Collection ZIP · 2002 · Games](http://wwgp.qute.co.jp/2002/entry/wwgp2002_game_entry.zip)

## English reading copies

- [mahha/READEME.txt](#mahha-reademe-txt)

<a id="mahha-reademe-txt"></a>

### mahha/READEME.txt

[Original on Qute](http://wwgp.qute.co.jp/2002/entry/00051/mahha/READEME.txt) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

To School at Mach Speed!  /  READEME.txt  
English reference translation  /  WWGP 2002-51

•Title  
To School at Mach Speed!

•Genre  
Action

•About the author  
· Name  
Norio Shimizu  
· Email  
&nbsp;&nbsp;norio\_@urania.dricas.com  
· No website owned  
· Other information  
Digital Entertainment Academy 2 years

•How to use  
Transfer "040.fx" to the ROM area of WonderWitch card ridge using TransMagic. Run it on launcher screen and the title screen will appear.

You can play the game with START button on the title screen.

Use the following controls.

Acceleration  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;↑  
Move to left ←X\_KEY→Right  
↓ A\_KEY Acceleration  
Deceleration  
In the game, the enemy (the same type) that walks slowly forward is pulled out. Once you are stuck on the same type, you can hit the button as you can, and move left and right to remove it.

While avoiding enemies and leaving physical strength, it is the goal to go to school and to cross within the time.

•System requirements  
The following is the operating environment, but most of the WonderWitch card ridges may work.

WonderWitch ver1.1.1 or higher

IL and other items are not required.

· Supported hardware  
WonderSwan Color  
· OS version  
FreyaOS 1.1.1 or higher

•Concept \*  
In a word, "fast and brilliant, avoid and avoid!"  
General action game, shooting game, basic operation of "evade", I thought that the part is simple and can be enjoyed in the most active way.  
Highlights \*  
Key operations have been created to prevent complicated.

•Technical notes \*  
The most important system part of this program is "scroll".  
We use a method to draw scrolls by dots and draw the timings in the places where one line is not visible. However, if you draw simple, you can not Sync and rewrite one line on the screen, so you have to do some processing of drawing while adjusting the drawing part and timing, it was hard to do.  
To make it easier to create a map data that scrolls, such as a path that looks like a wall, we created a map of "for display" and "for judgment calculation" per. However, because of that, the amount of data becomes large, and the RAM capacity has exceeded. Take data for determining calculations in bits to solve it, and the solution to do calculations has been changed. This represents the four patterns of 0 and 1 and 2 and 3 in the char type in binary numbers,  
0,1,2,3,  
toiu deeta wo  ,  
00 01 10 11  
This is the data, and the 00 01 10 11 is the thrade number, and the 1c data creation, and the 3 (thrade 11) is the same as the data, the character value on the screen is extracted, I took a method to change the place where the character changes and examines the two-bit shift.  
These things are used to scroll a large amount of screens.

---

[← WWGP catalogue](../README.md)
