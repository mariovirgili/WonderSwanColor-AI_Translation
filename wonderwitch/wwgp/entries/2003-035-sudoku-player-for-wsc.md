# Sudoku Player for WSC

**WonderWitch Grand Prix 2003, entry No. 35**

kp · Puzzle

> Fill in a Sudoku grid on the handheld. The program checks your answer once all the cells are filled.

*Games · WonderSwan Color · 2 FX*

## Download from Qute (original archive)

- [nap.lzh](http://wwgp.qute.co.jp/2003/entries/entries/00035/nap.lzh) — Original package · 34.2 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| nap.lzh | `3f432d9fab5f1131cb174b140293910f6de2fe181d88eb6ec6594f2d6e718231` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2003/entries/index.html)
- [Collection ZIP · 2003 · All entries](http://wwgp.qute.co.jp/2003/entries/wwgp2003entry.zip)

## English reading copies

- [nap/doc/readme.html](#nap-doc-readme-html)
- [nap/doc/appendix.html](#nap-doc-appendix-html)

<a id="nap-doc-readme-html"></a>

### nap/doc/readme.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Sudoku Player for WSC  
Sudoku Player for WSC  
written by kp  
WWGP2003 Application Data  
Title: Nappure Player for WSC  
Entry :Puzzle Game  
About the author  
Author: KP  
Copyright © KNOMURA All Rights Reserved. \[knomura@k6.dion.ne.jp\]  
MonthlyMho  
How to use: Refer to the following order from the introduction method.  
Operating environment: see working environment.  
Concept: See Concept.  
Technical explanation: Please refer to technical explanation.  
· What is Nappure Player?  
Nappure Player is a program to solve the problem of the number place created by CHAiNS.  
· System requirements  
Nampure Players will work on WonderSwan Color and WanCr...  
· Installation  
Please transfer the nap.fx included in archive to /rom0. As sample.nap.fx is attached as a problem, if you transfer this to /ram0, you can play immediately.  
· Basic controls  
For Nappure Player, use the radar vertically. For this reason, Y1~4 will move the cursor, X3 will be determined, X4 will be canceled. In the following explanation, please read it as appropriate.  
· Screen layout  
The book name display section is divided into the upper part of the screen, the number display section, and the text display section. The text display is displayed in the current mode on the top left, the level of the problem at the top right, and the status of the problem is displayed in each lower right.  
· Menu  
Press X1 to, Go to the menu screen. On the menu screen, you can select categories on the left and right, and then select items up and down. Follow the menu instructions below.  
Select the 'Load Question' issue.  
Select the file of the 'Select Book' issue book.  
\[Clostion\]-\[Clear Number\] initialize all the numbers set.  
ending the \[exit\] program.  
· How to play  
For more information about the number place rules, see here.  
You can move up and down with the Y button. If you press the decision key in the place where you want to set the number, you will see the number 1~9, and then select the number up and down. If you set numbers to all cells, check the answer.  
· Selecting Issues  
You can choose the "Load Question" option from the menu to play. The problem that appears in gray or blue on the problem selection screen is not a problem, or you can not choose for the unfinished. The problem that orange color appears is a problem that has been solved in the past.  
· Help display  
By clicking the X2 button, you can display the hint. 3x3 blocks, columns, and if you have duplicate numbers on any of the weft columns, that mass appears red. Try if all the mass are filled and not displayed correctly.  
· Other information  
Comments, Bug report, etc., please contact knomura@k6.dion.ne.jp.

<a id="nap-doc-appendix-html"></a>

### nap/doc/appendix.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Appendix  
CHAiNS  
written by kp  
Number Place ~Basics~  
In the 9x9 mass, follow the rules and put 1~9 numbers. 1 to 9 numbers are entered in 3x3 surrounded by a thick line. Also, vertical columns, horizontal columns are one to nine numbers each.  
↑In the case of such a problem, ↓This is.  
Concept  
The space is less and simple so that you can get the flash space.  
Technical notes  
Text display (ex\_text.c)  
I use my own work because there is no text display related function in color. It is possible to use it because it is possible to draw vertically or display when it is vertically (turn right 90° and output). It corresponds to all display modes (grayscale, 4 colors, 16 colors, 16 color packs), so it is a little slow, but you can also use it because the source is also attached.

---

[← WWGP catalogue](../README.md)
