# CHAiNS for WSC

**WonderWitch Grand Prix 2003, entry No. 34**

kp · Puzzle creation tool

> A puzzle design tool that also works as a solver.

*Freestyle · WonderSwan Color · 1 FX*

## Download from Qute (original archive)

- [chains.lzh](http://wwgp.qute.co.jp/2003/entries/entries/00034/chains.lzh) — Original package · 45.9 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| chains.lzh | `dfb15d2321c80bf587c47e69edb3b0d7d40df14d230899a6aa5d6d2fa3660329` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2003/entries/index.html)
- [Collection ZIP · 2003 · All entries](http://wwgp.qute.co.jp/2003/entries/wwgp2003entry.zip)

## English reading copies

- [chains/doc/readme.html](#chains-doc-readme-html)
- [chains/doc/appendix.html](#chains-doc-appendix-html)

<a id="chains-doc-readme-html"></a>

### chains/doc/readme.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

CHAiNS for WSC  
CHAiNS for WSC ver0.95  
written by kp  
WWGP2003 Application Data  
Title: CHAiNS for WSC  
Entry :Support for creating puzzles  
About the author  
Author: KP  
Copyright © KNOMURA All Rights Reserved. \[knomura@k6.dion.ne.jp\]  
MonthlyMho  
How to use: See how to use specific.  
Operating environment: see working environment.  
Concept: See Concept.  
Technical explanation: Please refer to technical explanation.  
· About CHAiNS  
"CHAiNS" is a program to support the creation of a number place (sudoku) Pencil Puzzle. See "How to use" for how to use it.  
· System requirements  
CHAiNS works on WonderSwan Color and WanCr  
· Installation  
Please forward the chains.fx included in archive to /rom0/. Also, because the configuration file, the problem file is automatically generated to /ram0/, it is recommended to keep it empty.  
· Basic controls  
CHAiNS uses the radar vertically. For this reason, Y1~4 will move the cursor, X3 will be determined, X4 will be canceled. In the following explanation, please read it as appropriate.  
· Menu  
Press X1 to, Go to the menu screen. On the menu screen, you can select categories on the left and right, and then select items up and down. Follow the menu instructions below.  
When creating a problem  
\[Succestion\]-\[So: Detail\] Determines the problem using the assumption. Also, check whether the problem is not broken at the same time, or whether there is no double-action.  
Check the validity of the \[Propr:\]-\[Propr: 2\] problem (whether to solve the issue with the number of the expression).  
Set the 'Set Level' level. See "Level Display" for details.  
\[Clostion\]-\[Clear Number\]Initialize the number set.  
Initialize the number and the number of the expressions set to \[Cear All\].  
Move to the mode to solve the problem created by \[Solve Mode\]. For more information, see "Solve mode" in "Mode Description".  
Load the problem from the File-Load file.  
Write \[File\]-\[Save\] problem to file.  
Erase File-Delete issue.  
\[File\]-\[Copy\] Copy the problem that is saved.  
\[File\]-\[Exit\] program can be finished.  
Select Book  
\[Book\]-\[Make Book\] Create a new issue  
\[test\]-\[shuffle\]Change the number randomly.  
\[test\]-\[reverse x\]Inverts to X-axis direction.  
\[test\]-\[reverse y\]Invert to Y-axis direction.  
\[test\]-\[change xy\]X-axis and Y-axis are replaced.  
\[test\]-\[rotate\] rotates 90° to the left.  
In the answer mode  
Move to \[Make Mode\] problem creation mode.  
· Screen layout  
The book name display section is divided into the upper part of the screen, the number display section, and the text display section. The text display is displayed in the current mode on the top left, the level of the problem at the top right, and the status of the problem is displayed in each lower right.  
· Mode  
CHAiNS has three main modes. You can check which mode is currently, by the symbol on the top left of the text display. Then we will explain the contents of each mode.  
Numeric setting mode  
In the mode of setting numbers, this mode is set when starting. Move the number to the number you want to set with the cursor move key, and press the decision key, the configurable number will appear, and then select the number up and down, and decide. If you want to cancel the number set, you can cancel the number that is set by holding the cancel key in the mass. The "N" symbol is displayed in the mode display section.  
Tip Setting Mode  
When setting the number, press X2 to move to hint setting mode. In this case, you can decide the mass (hide) to be expressed by pushing the decision key in any mass as well as the number setting mode. You can also cancel with the cancel key. The "H" symbol is displayed in the mode display section.  
Sorve Mode  
Select "Solve Mode" from the menu to transition to the solve mode. In the solve mode, you can set numbers of other than hint mass. The setting and cancellation of numbers is the same as the number setting mode. The "S" symbol is displayed in the mode display section.  
· Level  
You can change the level of the problem with \[Set Level\]. Since the level setting is switched to the level, select the level right and left.  
· Status  
Shows the current state of the problem. There are four marks, each from the left, whether or not, whether there is a change, space or not, the validity of the problem, or not. Below are the details of each.  
Changes  
Shows whether the problem is changed. If there is a change, the red will light up.  
Unset mass  
Shows whether there is a location not set to the problem. If all are buried, the blue will light up.  
Problem Validity  
A hint indicates whether a single solution is desired by the number of mass. The result of running \[Screen\]-\[Propr\], if a single solution was desired, the green will be lit.  
Contact Us  
If you have a problem answered with nap-player, the orange color will be on.  
· Problem files  
CHAiNS manages problems in a book unit. One book can contain up to 20 problems. The current book is displayed in the top of the screen, and all of the menus are \[Load\], \[Save\], \[Delete\], and \[Copy\]. If the book is not selected, the book name display will show "no file", \[Load\], \[Delete\], and \[Copy\]. When \[Save\] is done in this state, the book will be automatically generated. You can also generate a new book by choosing Make Book from the menu.  
If you want to edit the book you created before, select Select Book from the menu, and select the book on the left and right.  
· Specific usage  
CHAiNS can also be used as a solver, as a problem-creating support tool. Here, we show how to use each application.  
· How to use as a solver  
Get the problem first. Search online, buy magazines, etc. After you get the problem, you just need to enter the number. When you start, you can enter the number input mode. It should be almost unsolved when you enter all the numbers. If you have a simple problem, you might have an answer before you can enter all the tips.  
In case of a difficult problem, you may not be able to solve all the numbers. In this case, select \[Solve Detail\] from the menu. If the correct (single) problem is, it is always possible to solve. If you can’t solve it, check the number you entered.  
· How to use as a problem-creating support tool  
Unfortunately, "You can do this" cannot be shown. Here are only simple steps.  
Determine the position of the number  
Move to the hint setting mode with the X2 button and decide the position of the index.  
Use the hand muscle to determine the number  
"To make a number of cells X, I will set the number while thinking about the hand muscle when you solve it in the case of "you have to put Y here". The number is set, the number is determined. Let’s go to the comfort.  
Check validity  
When all the cells are buried, execute \[Sustion\]-\[Propr\]. You can check the validity of the problem. Here, "Single solution was desired. If it is displayed, it is established as a problem.  
toi temiru  
Move to the answer mode in \[Solve Mode\] and try to solve it.  
Save  
Back to the problem creation mode, save it without forgetting. You can play it with nap-player.  
Try to make a sudoku in "Puzzle Palace".  
· Promise  
The promise of using CHAiNS.  
The source code included in the archive of CHAiNS is freely modified.  
If you want to change the source code included in the archive of CHAiNS, and you want to publish the modified source code or the binary you created using it, please make sure to make it clear.  
The damage caused by using CHAiNS is not responsible.  
You can solve the issue of the magazine with the prize in CHAiNS and apply it and you can also enjoy the prize.  
Post the issue created in CHAiNS to the magazine, and it is also possible to get the posted fee.  
Let’s eat well.  
· Revision history  
\[2003.06.01\]WWGP2003 Application Version  
\[2002.10.15\] Release  
\[2002.----\]  
· Other information  
Comments, Bug report, etc., please contact knomura@k6.dion.ne.jp.

<a id="chains-doc-appendix-html"></a>

### chains/doc/appendix.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Appendix  
CHAiNS  
written by kp  
Number Place ~Basics~  
In the 9x9 mass, follow the rules and put 1~9 numbers. 1 to 9 numbers are entered in 3x3 surrounded by a thick line. Also, vertical columns, horizontal columns are one to nine numbers each.  
↑In the case of such a problem, ↓This is.  
Concept  
I thought that the space was less simple, and it was bigger than I thought. Another thing is that it is the main thing of "creation support" so I was trying to make problems intuitively.  
Technical notes  
I don’t have to do anything difficult especially, so I don’ts have to be too busy.  
Number Place SOLVER (nap\_e.c)  
If each mass is not linked with a pointer, special rules (such as the number of 1 to 9 is also included) should be able to be implemented relatively easily. Also, because I use recursion to check multiple solutions, I think that it will be a good material to study recursion.  
Menu display (menu.c)  
Because we are managing submenu by function pointer, it may be nice to study function pointer.  
Text display (ex\_text.c)  
I use my own work because there is no text display related function in color. It is possible to use it because it is possible to draw vertically or display when it is vertically (turn right 90° and output). It corresponds to all display modes (grayscale, 4 colors, 16 colors, 16 color packs), so it is a little slow, but you can also use it because the source is also attached.  
Nonsense  
I wrote above, but it was very small at first, but it became bigger. Of course, I think that it is very small to use almost all flashes, but this time I think that I was able to satisfy it. However, I think that the future issue is a lot of fun, Nampure Players have a file size (planned), but I think that UI is not confusing, and I want to redo it with Nampure players.  
In the first place, I thought I would like to write a program that I would like, because I can't make a problem. Originally, I was planning to make only the player, but I can’t play without any problem. However, I don’t like this number place puzzle. It is rather bitter and it is not as much as possible. To create a problem, of course, it is difficult to solve the problem because it is more supple than the act of solving the problem, I will not be able to make the problem without this program (the simple thing is not possible).  
If possible, I think that you can not publish the problem that I made using this program. I think that I should be doing that to avoid the bitterness of making problems (laughs), for example, I think that it will be similar to the relationship between WonderWitch and WonderWitch Player now. People who want to make problems are making, solve problems. However, you can always make people to solve them, and you can make them if you want to make people to resolve them.  
If you have never seen the number place before, please feel the interestingness of making puzzles to those who have just solved the number place so far.

---

[← WWGP catalogue](../README.md)
