# Rare Cheesecake

**WonderWitch Grand Prix 2001, entry No. 129**

Satoto (Tsujigiri no Tsuji software group)

> Finish the supplied stages and try creating your own levels.

*Open · 1 FX*

## Download from Qute (original archive)

- [cheese.lzh](http://wwgp.qute.co.jp/2001/entry/00129/cheese.lzh) — Original package · 15.7 KiB

### Individual WonderWitch files (1)

A single FX file may need other resources. The original package keeps the files together.

- [cheese/cheese.fx](http://wwgp.qute.co.jp/2001/entry/00129/cheese/cheese.fx) — FX · 14.4 KiB

### More from Qute (1)

- [cheese/README.txt](http://wwgp.qute.co.jp/2001/entry/00129/cheese/README.txt) — Original document · 3.9 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| cheese.lzh | `72e5fe7b00530b1213d0a1fbe342ad4e391528e6729f8976f47cbd723eb76290` |
| cheese.fx | `71ae8d512ebdeadffaa5b5cd5e0fc1f65ad5cbb86c237eb61763e5f90c5febe3` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part C](http://wwgp.qute.co.jp/2001/entry2001c.zip)

## English reading copies

- [cheese/README.txt](#cheese-readme-txt)

<a id="cheese-readme-txt"></a>

### cheese/README.txt

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00129/cheese/README.txt) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Rare Cheesecake  /  README.txt  
English reference translation  /  WWGP 2001-129

\-------------------------------------------------------------------------------  
\[Title\]  
Rare Cheesecake  
\-------------------------------------------------------------------------------  
\[Maker\]  
Satoto (Tsujigiri no Tsuji software group)  
\-------------------------------------------------------------------------------  
\[System requirements\]  
· WonderSwan ( mono-swan)  
· WonderSwan Color (Color display)  
\-------------------------------------------------------------------------------  
\[How to use\]  
Transfer the executable file "cheese.fx" to the WS body,  
Run from the launcher.  
"How to play"  
Get the "rea cheese" by operating the "pochi" of the catfish!  
Clear all 12 faces!  
\[Title screen\]  
· I'll start auto demo suddenly (laughs)  
· Press A to menu opens.  
X1, X3 button, and then set A button.  
Start the game with "Game Start".  
End the game with "Stop games".  
Cancel by "Cancel". Cancel by B button.  
· Y4 button, sound on, can be turned off. The first is on.  
· You can adjust the game speed (weight) with Y1, Y3.  
The speed will rise when the weight is reduced. The first is 2000.  
\[Game screen\]  
· On the left field of the screen, there are many.  
"Pochi"......It is a scent. With X1~4 button, move up and down to right and right.  
"Cheese"...the goal. When there are multiple, any goal is.  
"Kab"......This is not allowed to move. I can not move. I cannot eat.  
"arrow board"... It is forced to move in the direction when riding.  
"Ice plate"... When you ride, you will move as it is.  
"Sun"... Takes the eye and the eyes will spread. It is not possible at the maximum.  
"Moon"......... Takes the eyes narrow. It is not possible at least.  
· Press A to menu opens.  
X1, X3 button, and then set A button.  
Cancel by "Cancel". Cancel by B button.  
Restart from the beginning of the face.  
Go back to the title screen with "To title".  
· You can not go outside the field. You will have a wall around.  
· If the movement by ice or arrow board is hitting the wall, stop on the spot.  
If you don’t use this well, you can’t clear it.

\* There is a backing. Look at the source and look for it.  
\-------------------------------------------------------------------------------  
\[About Face Data\]  
If you have cleared all stages, let’s create your own face.  
· stage\_data in source file "cheese.c" is the data of the face.  
· 0 blank, 1~4 arrows up and down, 5 ice, 6 walls, 7 sun, 8 month, 9 cheese.  
· Write the start coordinates to my\_xy. The upper left is 0,0.  
· The field size is vertical to field\_wh, and in the horizontal order.  
· Write the first visibility to field\_disp\_size in 0-4.  
\*Please note that the data includes titles and endings.  
First for title, last for ending.  
· Change the number of macro LAST\_STAGE when the total number of surfaces is changed.

Compile, convert to transfer format is normally supported.  
(Refer to 53~54 pages of the instruction manual. )  
The file is "oki. ''.  
I can only try LSI-C but I should have problems with Turbo C.  
\-------------------------------------------------------------------------------  
\[Copyrights\]  
This software is in the hood.  
This software is distributed, but it is okay to go freely,  
Please note that the contents are not distributed. Please make sure to enjoy them alone.  
\-------------------------------------------------------------------------------  
\[Contact\]  
In the soft-prototype circle "Tsuji-no-Tsuji", we develop various game software  
. Around March 2001, the following URL will be available for the software.  
(I am planning to do it. It is now totally different)  
If you have any comments, comments, etc., including this software, very  
Please feel free to contact us.  
Also, if you make an interesting stage, I would be happy to send it to the author.

Satoto  
	e-mail: gaz@ma4.justnet.ne.jp  
	URL:    http://www4.justnet.ne.jp/~gaz/  
\-------------------------------------------------------------------------------

---

[← WWGP catalogue](../README.md)
