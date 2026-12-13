# Time Killer

**WonderWitch Grand Prix 2001, entry No. 102**

Hidehiko Iwasaki

> A short game with a separate menu that appears after you clear it.

*Open · 5 FX*

## Download from Qute (original archive)

- [hima.zip](http://wwgp.qute.co.jp/2001/entry/00102/hima.zip) — Original package · 43.2 KiB

### Individual WonderWitch files (5)

A single FX file may need other resources. The original package keeps the files together.

- [hima/01941.fx](http://wwgp.qute.co.jp/2001/entry/00102/hima/01941.fx) — FX · 256 B
- [hima/11982.fx](http://wwgp.qute.co.jp/2001/entry/00102/hima/11982.fx) — FX · 256 B
- [hima/30003.fx](http://wwgp.qute.co.jp/2001/entry/00102/hima/30003.fx) — FX · 256 B
- [hima/hima.fx](http://wwgp.qute.co.jp/2001/entry/00102/hima/hima.fx) — FX · 38.9 KiB
- [hima/stepview.fx](http://wwgp.qute.co.jp/2001/entry/00102/hima/stepview.fx) — FX · 3.3 KiB

### More from Qute (1)

- [hima/README.txt](http://wwgp.qute.co.jp/2001/entry/00102/hima/README.txt) — Original document · 10.8 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| hima.zip | `9146826e3e6648e286f40617fec7b70187684b4906b432a2332767d3e0a10579` |
| 01941.fx | `17d0ca827dc182cca1b48f4619638e319d58c8fdfb8bbb80cf8d5a89c4525667` |
| 11982.fx | `48b4eefc9913131987de8ce592f6a3f5bd0faddc91227d8f7ac8f38ca2d508af` |
| 30003.fx | `38147af2b64838d4d52c4b5c07ad5af91b31aeff5b92a192ab4a02b928178ab3` |
| hima.fx | `ade157067bbfb9977f531514f85a7b2737a85970549c5111a3d772720f601cd0` |
| stepview.fx | `11d03feb6b40fe8461cbcb2ec997dee25e600be2a68dc8af91327f35799b001c` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part B](http://wwgp.qute.co.jp/2001/entry2001b.zip)

## English reading copies

- [hima/README.txt](#hima-readme-txt)

<a id="hima-readme-txt"></a>

### hima/README.txt

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00102/hima/README.txt) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Time Killer  /  README.txt  
English reference translation  /  WWGP 2001-102

• Title •

Time Killer

This is a set of "free cells" and "speed" using a Trump.  
Delicious

• Author information •

iwasaki@ncc-net.ac.jp

• Operational Environment •

kinou kishu : WonderSwan  
&nbsp;&nbsp;&nbsp;OS  :FreyaOS 1.0.3  
&nbsp;&nbsp;&nbsp;BIOS :FreyaBIOS 1.0.0  
Memory : program area 37KB + 3KB  
Work area 128B (Settings/Save results)  
Save the initial placement data and clear procedure of the card  
Work area is required to be free.

\* The executable file is compile with LSI-C.

• Recording files •

&nbsp;&nbsp;hima.fx  
program The executable file of the main body. Transfer to the program area and execute it.  
&nbsp;&nbsp;01941.fx,11982.fx,30003.fx  
Free Cell Card Placement Data File. Free File Name  
Corresponsible to the cell problem number. If you transfer to the work area, these  
Play with card placement on the problem (you can play games without transfer).  
&nbsp;&nbsp;stepview.fx  
This is a tool to display the contents of the file that saved the clear procedure. program  
Transfer to the area and execute. If the file is not saved clear procedure  
Cannot run (you can play games without transfer).  
Files in src  
source file. I think you can MAKE as it is with LSI-C.

• Concept •

A little scream. Feel free to play, casually interrupted.

I had a time to take a train to work, so I had the concept above  
I made it (note 1). Then, I used to WonderWitch.  
However, there is no characteristic of this, so I am passionate about free cells of the world.  
We added some features that could support people who are familiar with (Note 2). Free  
How much is the user of WonderWitch burning in the cell?  
I don't know.

Note1 I feel that making itself was a stump (Note 3)...

Note 2 You can find a variety of keywords "free cells" in goo.  
I found the first time that I could have a pattern that is not solved.  
"1" is "the world famous number"?

Note 3 In fact, the third part of SPAROBO COMPACT 2 was released,  
I can only imagine my own appearance.

Note 4 I want to stop doing spa robots on commuting train even after 30...

• Appeal Points •

You can challenge any time to the Windows version of Free Cell.  
You need to manually enter the placement. Also, "How to clear the steps"  
For those who can’t remember, you can also reproduce the clear procedure.  
The result of adding those functions from the other, the speed is just a tail  
I'm not. I'm sorry.

• How to use (operation description) •

Transfer hima.fx to the program area of WonderSwan and launch "Himbus"  
Please start the title screen.  
If you play Windows version Free Cell issue # : 2, # 1 : 2,# 30003,  
0 Please transfer the CV to the work area. \[01941.fx, 11982.fx, 30003.fx\]

• Title screen

You can select the following items. Move the cursor with X button, and set with A button  
. You can return to shell with START.

· FREE CELL  
Play Free Cells.  
· SPEED  
Play speed.  
· OPTION  
You can check the results and change the computer level of speed.

• Free Cell

By repeating the operation of "Select the mobile card → determining the destination",  
The game is going on.

\*The order of the card is random, so there may be patterns that cannot be cleared.  
sniff. snack.

X : Move cursor  
A : Selecting Cards/Determining the destination  
\*Hover over the selected card and press A to,  
Move to the free cell that has the card available.  
\* If you see a message """ ""  
A button to move columns, and only one move  
kotoninarimasu  .  
B : Cancel the post  
Y3: Scroll down to the screen (plays outside the display screen at the top/bottom)  
Y1: Undo scroll  
Y2: Displays a card in the cursor position column in order  
Y4: Card Search Function  
If the card is not selected  
Displays the card overlapping to the card at the cursor position.  
Cards are selected  
Displays the cards that are stacked with the selected cards. However,  
I think that most cases to move multiple cards together,  
Selected cards will be determined by the column.

Examples  
Black9 Black3 Black5  
Red8 Black7 Red4  
Red2 Red6

Cards for red 6 when the card is overlapping in this state  
The function of the search will be the following behavior.

· Turn the cursor on red 6 and press Y4 to display "black 5"

· Select red 6 and press Y4 to display "red 8" inverted (black 7 layer)  
can be

START:Display of Suspended Menu  
In the Suspended Menu, you can select the following items.  
· UNDO  
Cancel the previous operation. If this operation is done, even if cleared  
WIN (Cleared number of times) will not be counted. 129th or later  
If you run UNDO, you will be able to return to the 128th hand.  
· RESTART  
Back the card line to the initial state and redo it from the beginning. This  
Operations do not affect the results. Also, the UNDO in the previous play  
"Undo" is selected even once even if selected  
Game Starts.  
· GIVE UP  
Return to the title screen. This operation is "LOSE" (GIVE UP)  
1 times).  
\* The card you can move will not be automatically ending.  
Select GIVE UP  
· YIELD  
Suspend play and return to the shell. Spend/reju the shell  
- If you have to switch off the power, you can resume from the interrupted place.  
\* The shell function must resume.  
If you use Meg,  
Suspended : YIELD selection → START button → Power off  
Reopen : Power ON → 2nd from the menu of the launcher  
Select "hima"

\* Close menu with B button.  
\* If you have not moved the card once, UNDO and RESTART will be displayed on the menu.  
Not displayed.

· Save and replay mode clear instructions  
When you clear the game, you will see the menu after clearing. Here,  
The following items come in the selection:  
· SAVE Opr  
Save this clear procedure to "/ram0/hima.stp".  
Transfer to PC or check with "stepview" program  
dekimasu  .  
\* Windows version of freecell and card movements are different, so the Windows version of the solution is  
Less hands than you.  
· REPLAY  
Reprogram the clear procedure. If you have a non-START button, proceed one by one.  
Please click START button if you want to stop on the way.

\* Go back to the title screen while the menu is displayed.  
\* Operation procedure is only recorded from the beginning to the 128th hand.  
If you have more than 129 hands, the sampling will be ending on the 128th hand.

• Speed

1. First, it is displayed as "PUSH ANY KEY", so it has WonderSwan vertically.  
Please change.

2. Press the appropriate key to start the game, and you can use your computer card.  
aligned automatically.  
\* Speeds are arranged in a horizontal line, but due to the convenience of operation  
This game is a cross-shaped card. It is a sense of discomfort until you get used to it.  
However, this is the most operability and I am familiar with it.

3. Countdown is performed, and both people will be able to take one card at the same time.  
This is also done automatically.

4. Place the cards aligned before you.  
Y : Move the cursor (the cursor will be back to the center if it is released)  
X1: Turn left on the card at the cursor position  
X3: Right card at cursor position

5. If the card is placed in front of you, it will be less than 4 cards.  
shimasu  .  
Y : Move cursor  
X4: Add one card to the cursor position

Repeat 6.4 and 5 and return to 3 if the cards that each other are gone.  
\* Cards are provided if the total of the cards and the cards are less than 4 cards.  
The card is not allowed. In this case, the card is arranged in step 2.  
You can select the card that you want to go to the place from the inside.  
Y : Register the card you want to leave after countdown

7. The game ends when the game has put all the bills on the spot.  
wins and loses,  
X3 : Replay  
Other : Title  
Wait for selection.

\* When you tap START during the play, the interrupt menu will open. The interrupt menu  
You can select the following items.

· EXIT  
Stop the game and return to the title screen (to lose).  
· YIELD  
Stop playing and return to the shell.

\* Close menu with B button.

• Options

The following setting/command will appear to be displayed on the screen. Each item is displayed in X button.  
You can change the settings.

· FREE CELL CARD LOAD  
Specify the card position when free cell play. Card placement is the file name  
is saved in a file with a 5 digit number.  
Select the file name.  
If this is OFF, the card placement of the free cell is randomly determined.  
· SPEED LEVEV  
X2, X4 button can change the level of the computer speed.  
EASY/NORMAL/HARD  
· EXIT  
Press A to,Back to the title screen.  
· EDIT  
Press A to,Editing Free Cell Card Placement  
Move to mode. The file name is specified by CELL CARD LOAD.  
If it is, the card placement of the file is loaded at the time of the edit start.

The results of the screen will be displayed on the right side of the screen. The results of a SPEED are LEVEL.  
Change the setting to make it compatible with LEVEL.

• Eddid mode

Enables saving card placement for free cells. Two selected cards  
Change the card placement by repeating the operation of the exchange.

A : Card selection/exchange  
B : Cancel the post  
X : Move cursor  
START: Show Suspended Menu  
In the Suspended Menu, you can select the following items.  
· SAVE  
Save the card placement in the file. Select this item and continue  
The file name input screen is displayed, so the file name is 5 digits in X button.  
Please enter the number.  
When entering the file name, please use the following button.  
X: Change filename  
A — Confirm  
B — Cancel  
· EXIT  
Stop edit and return to the options screen.  
· YIELD  
Stop the edit and return to the shell.

\* If you don’t select SAVE, data will not be saved.

There is no particular place where technical commentary is required. In the repeat of adding the function, it is quite  
It’s getting dirty sauce and it’s getting.

End of README.txt

---

[← WWGP catalogue](../README.md)
