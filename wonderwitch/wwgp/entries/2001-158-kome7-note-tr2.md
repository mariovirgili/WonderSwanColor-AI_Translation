# Kome7 Note TR2

**WonderWitch Grand Prix 2001, entry No. 158**

Tatsuya Kudo

> Enter Japanese text, including kanji conversion, with a radial menu on the handheld.

*Open · 2 FX*

## Download from Qute (original archive)

- [ksnoteTR2.lzh](http://wwgp.qute.co.jp/2001/entry/00158/ksnoteTR2.lzh) — Original package · 160.2 KiB

### Individual WonderWitch files (2)

A single FX file may need other resources. The original package keeps the files together.

- [ksnoteTR2/ksnote.fx](http://wwgp.qute.co.jp/2001/entry/00158/ksnoteTR2/ksnote.fx) — FX · 34.6 KiB
- [ksnoteTR2/urp\_dic.fx](http://wwgp.qute.co.jp/2001/entry/00158/ksnoteTR2/urp_dic.fx) — FX · 158.3 KiB

### More from Qute (1)

- [ksnoteTR2/README.txt](http://wwgp.qute.co.jp/2001/entry/00158/ksnoteTR2/README.txt) — Original document · 19.9 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| ksnoteTR2.lzh | `c837ff9006a4d33fce7510e7a73554f913206e2ec0f0f19c15db3817a10ecd14` |
| ksnote.fx | `112e1e3a5b1a7dfdff7fac2f33f5fa87d10f2306163810bddb7f85e1429dd1d1` |
| urp\_dic.fx | `0aa428150251d70a5c694e182220f9f793c43d9d9a4b62a7521cd934f0020e7a` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part C](http://wwgp.qute.co.jp/2001/entry2001c.zip)

## English reading copies

- [ksnoteTR2/README.txt](#ksnotetr2-readme-txt)
- [ksnoteTR2/tool/README.EUC.txt](#ksnotetr2-tool-readme-euc-txt)

<a id="ksnotetr2-readme-txt"></a>

### ksnoteTR2/README.txt

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00158/ksnoteTR2/README.txt) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Kome7 Note TR2  /  README.txt  
English reference translation  /  WWGP 2001-158

Title: Kome7 Note TR2

Author: Tatsuya Kudo

How to use:  
transfer ksnote.fx and urp\_dic.fx to /rom0,  
Run /rom0/ksnote.  
For more information, please see the following tutorials:  
Please refer to.

System requirements:  
swan-swan-shaw-shaw  
Farm Version:  
			Freya 1.0  
			BIOS  1.0.0  
			OS    1.0.3

Concept:  
WonderSwan Only, Kanji Conversion  
Enter Japanese.

Highlights:  
The character input is a special menu method called pie menu  
It is used, and you get used to it, so it is possible to enter it at a speed.  
Kanji conversion is a method similar to 'K',  
Small dictionaries also perform practical kanji conversion.

Rice 7note Tori no et al.2 (Included with Kanji Conversion Dictionary)  
Tutorial  
							(C) 2001 ROYALPANDA

1. Setup

1.1. Transferring executable files

Transfer ksnote.fx to /rom0.  
Next, tap:

File name ksnote  
Description Rice 7note

1.2. Transfer of dictionaries files

You need to have a dictionaries for kanji conversion.  
Transfer urp\_dic.fx to /rom0. Tap the following button.

File name urp\_dic  
Description urp\_dic

Transfer to Meg shell created by c.mos because the size is over 64KB  
It seems that you can't. You can transfer Meg (default shell).

1.3. Check availability

executing, tap /ram0 to regg.dat and ksnote.txt.  
Please confirm that /ram0 has more than 16KB space because each 8KB is used.

2. Use

2.1. Start and End

When you run ksnote, the following screen appears, wait for the file name to open  
narimasu  .

\+----------------------------+  
\|                            \|  
\|                            \|  
\|+--------------------------+\|  
\|\|Enter the file name to open \|\|  
\|\|                          \|\|  
\|\|/ram0/ksnote.txt\<         \|\|  
\|\|                 ^          \|\|  
\|\| \[Next page\] decision \[Previous page\] cancellation \_ \_  
\|+--------------------------+\|  
\|                            \|  
\|                            \|  
\|                            \|  
\|                            \|  
\|                            \|  
\| ↑  indicates a question   ah   such things as ...  \|  
\| ← → Control \|  
\| ↓ ↓ did naha \|  
\|                            \|  
\+----------------------------+  
Opening screen

Edit the file you entered here. If the file does not exist  
The size is 8KBytes.

The way to input characters is explained in the future, and now,  
Press the Y3 button while holding the A button.  
/ram0/ksnote.txt file is edited.

Enter the file name, and it will be the basic screen like this.  
The upper window is the text input area. The file name you entered  
(/ram0/ksnote.txt) is currently in existence, and the contents are loaded.  
hyoujisa remasu  .

The flashing triangle represents the current cursor position.

\+----------------------------+  
\| +------------------------+ \|  
\| \|                        \| \|  
\| \|^                        \| \|  
\| \|                        \| \|  
\| \|                        \| \|  
\| \|                        \| \|  
\| \|                        \| \|  
\| \|                        \| \|  
\| \|                        \| \|  
\| \|                        \| \|  
\| \|                        \| \|  
\| \|                        \| \|  
\| +---------------Free 8192+ \|  
\|                            \|  
\| ↑  indicates a question   ah   such things as ...  \|  
\| ← → Control \|  
\| ↓ ↓ did naha \|  
\|                            \|  
\+----------------------------+  
Basic Screen

Let’s finish it once.  
When you press START key, the following menu will appear.

+- Menu +  
	\|     \|  
\|→Paste  
\| Scope\|  
\|  Save  \|  
\| End \|  
	\|     \|  
	\+-----+

When the menu is displayed, move the -\> with X, Y button, and decide with A button.  
B button is canceled.

Select the "End" item and press A button to finish.

If the text is changed, the following menu is  
arawa remasu  .

+-Files are updated+  
\|              \|  
\|→Save and End \|  
\| Dispose of edits and ending \|  
\|              \|  
\+--------------+

In this case, save the file and then finish it, or change the last save  
Please choose whether to destroy and finish.  
If you cancel by clicking the B button, you can go to the basic screen.

In the next section, we will explain how to operate.  
Please show the basic screen with the same procedure as now.

2.2. Text entry

2.2.1. Basic Operation

Under the screen, there is a area that is displayed as "Kah ya... N is".  
This is a type of menu that is specified in the direction of the pie menu.  
8 items are supported in 8 directions of the upper and lower and lower and the diagonal, respectively, by X button.

The pie menu of the rice seven notes is 2 hierarchies. The first one is  
In the first hierarchy, this is called the top menu. Selecting items from here,  
The second hierarchy of the menu will appear. This is called the submenu.  
If you select an item, the character of the selected item will be entered.

Try to press the X4 button (right). The submenu will appear as follows:

sing  
s s r  
shu   so   sho

Next, press the X1 button (upper). The cursor position is "and"  
The menu returns to the top menu. This is done by entering a single character.  
If you select the middle item in the submenu (in this example "Sa"), press A button.

Basically, select the vowel in the top menu, and select the bass in the submenu.  
The vowel corresponding to the direction in the submenu is the same as any submenu.

2.2.2. Canceling Submenu

In the submenu, items that are not displayed are for cancellation,  
Return to top menu without entering characters. Also, press B button  
Cancel

Press B to, at the cursor position  
"▽" will appear. This is in Kanji Conversion mode, in Chapter 3.  
In the current stage, press the B button again. Canceled and return to the original.

2.2.3. Shift

In the top menu, A button works as a shift key.

Press the A button in the top menu. While you press, the menu changes.  
A button is released and it returns to the original. A button is pressed while the menu is displayed.  
The shift menu is called.  
Press the A button and press the X button to select the item in the shift menu.

In the shift menu, there is a "Make" "Lake" not in the top menu.  
Also, turbidity, semi-turbidous sound can be input.

2.2.4. Special characters

Relentless sound can be input in the diagonal direction of the submenu, item at the top right of the shift menu  
You can also type from.  
The sound repellent, stimulant and "Wagyu" are located in the upper right of the top menu (or lines).  
In addition, the following characters can be input. There is no submenu.  
long-vowel mark   .   ,  · " "

2.2.5. Mode Switching · Control Letter

The following items are available in the "Control" submenu:

kana katakana input mode.  
Alphanumeric characters ASCII character input mode.  
I wonder It becomes hiragana input mode.

Retreat Turn off the first character just before the cursor, and the cursor will move to the left.  
Tab (character, key) Type the tab.  
Blank Enter a space.

Beginning of a line (of writing) The cursor will move to the top of the line.  
New line kaigyou shimasu  .  
One's future The cursor will move at the end of the line.

2.2.6. Tips

Selecting items will not decide until you release all keys.  
By holding the X button and turning it without leaving it, the submenu will be  
hyoujisa remasu  .  
If you do not press X button, you can use the shift menu while you press A button.  
, Press X to, until you have left the submenu,  
A button is switched to shift state every time you press.

You may find the desired character in this way.

2.3. Compilation

You can use the Y button to move the cursor or edit the text.  
At the bottom left of the screen, you will see what Y button works.  
This area is called the editorial guide.

2.3.1. Move cursor

In the top menu state, the arrows are displayed in the editing guide.  
In this state, you can move the cursor with the Y button.

2.3.2. Page Jump

Press Y1,Y3(Y button up and down) while holding the A button, the cursor will move in the page unit.  
The editor guide will show "previous" "first page".  
Press and hold, repeat the process.

2.3.3. Space/Backspace

Press the Y2 (right) key while holding the A button, enter the space.  
Press the Y4 (left) key while holding the A button, delete the character just before the cursor,  
Move the cursor to the left.

This two is the same as the "control" submenu, but it repeats gently.

The editor guide will show "blasmatic" receding.

2.3.4. Other information

Y buttons are, but they are changed depending on the state, and they are returned as needed.

3. ReasonableEgg

ReasonableEgg is a kanji conversion method of BeginnerK style.  
Convert by word. Convert start position and send the temporary name position  
The user has the characteristics of specifying.

3.1. Basic Kanji Conversion

Normally, in Normal mode, the two chapters will be explained.  
In this mode, the input character is input as it is.

3.1.1. How to convert Kanji

Press B to, \[Read input mode\].  
At this time, the cursor position is ▽. Press and enter the reading.  
shiteikimasu  .  
For example, let's type "represent".

\< Press B button\>  
		▽

\<"""" and ""\>  
▽ utsu

Press the B button again at the last position of the sender.  
▽Show, \[Send temporary name input mode\].

\< Press B button\>  
▽ utsu ▽

Enter the sender name and it will be the "candidate selection mode".  
If you enter a word without a supplying temporary name, you can use the B button.  
Press.

\<Enter ""\>  
▼ to change

The next candidate in the B button or X2 button, the previous candidate will appear in the X4 button.

\< Press B button or X2 button\>  
▼ to project

Press A to confirm, the candidate is entered and returns to Normal Mode.

\< Press A button\>  
To project

3.1.2. Correction of input

"Return" ( select from the "A button + Y4 button, or "Control" submenu),  
Use to correct input.

When \[Read Input Mode\], 1 character is corrected.

\<" indicates speculation "" chi " to nyuuryoku \>  
▽ uchi

\<Enter "Return"\>  
▽ indicates speculation

When reading is not input (only when it is displayed), it returns to normal mode.

When \[Send Mode\] and \[Send Selection Mode\],  
Return to Read Input Mode.

\<\[Delivery name input mode\]\>  
▽ utsu ▽

\<Enter "Return"\>  
▽ utsu

\<\[Delivery name input mode\]\>  
▽ utsu ▽

\<Enter ""\>  
▼ to project

\<Enter "Return"\>  
▽ utsu

3.2. Special Conversion

3.2.1. Non-conversion

If not \[normal mode\], the Y1 button (top) becomes "unconverted" key, and press,  
The read is determined as it is. The edit guide will appear as "unchanged".

Even when you enter "return" in \[read input mode\] \[return temporary name input mode\]  
Same as unconverted.

3.2.2. Toggle Conversion

When \[Read Input Mode\] \[Send temporary name input mode\], Y3 button (bottom) becomes "Toggle" key,  
Press and confirm, read as follows and confirm.

Hiragana → Katakana  
katakana → hiragana  
Upper case → Upper case  
Upper case → Upper case  
Others → As it is

When \[Selection mode\] is also confirmed, the part of the send temporary name is not converted and it is  
Determine.

3.3. Dictionary Registration

When the candidate is done in the Candidate Selection Mode, it will automatically be the dictionaries registration mode.

3.3.1. Dictionary Registration Window

For example, convert "make-to-" to.

\+----------------------------+  
\| +------------------------+ \|  
\| \|▽ mioku ▽ \| \|  
\| \|                        \| \|

If you enter "to" it will be "candidate selection mode", but "see"  
There are no candidates. That is why, it becomes a dictionaries registration mode, such as  
The Dictionary Registration window appears.

\+----------------------------+  
\| +------------------------+ \|  
\| \|                        \| \|  
\|+--------------------------+\|  
\|\|Miki-buru \[Dictionary Registration\] \|\|  
\|\|                          \|\|  
\|\|\<                         \|\|  
\|\|^                          \|\|  
\|\| \[Change/Next\] decision \[Previous\] cancellation\|  
\|+--------------------------+\|  
\| \|                        \| \|  
\| \|                        \| \|  
\| \|                        \| \|  
\| +---------------Free 8192+ \|  
\|                            \|  
\| ↑  indicates a question   ah   such things as ...  \|  
\| ← → Control \|  
\| ↓ ↓ did naha \|  
\|                            \|  
\+----------------------------+  
Dictionary Registration Screen

In this window, type "Send"  
(see, "return", send, "relap").

\| \|                        \| \|  
\|+--------------------------+\|  
\|\|Miki-buru \[Dictionary Registration\] \|\|  
\|\|                          \|\|  
\|\| ken sou \< \|\|  
\|\|    ^                        \|\|  
\|\| \[Change/Next\] decision \[Previous\] cancellation\|  
\|+--------------------------+\|  
\| \|                        \| \|

Enter "Return" or "Next" ( A button + Y4 button). Then,  
"Settings" will be displayed as "Send" as "Setting-s" conversion candidate.

\+----------------------------+  
\| +------------------------+ \|  
\| \| to see (someone) off  \| \|  
\| \|   ^                     \| \|

"Send" is registered at the same time, and then "Send-and-Like/Row/Row" is registered.  
When converted, "see" is represented as a candidate.

3.3.2. Cancelation of registration

When you stop the registration of a dictionaries, enter "previous" ( A button + Y1 button).  
Or, type "Next" or "Return" in the state that nothing is entered.

3.3.3. Important point

When you send a word with a tummy name, in the Dictionary Registration window  
You can not enter the name of the sender. For example, "see" in the example above  
When you register, "see" as a "my" conversion candidate  
It will be displayed.

There is a limit on the number of words you can register. The capacity of the user dictionaries is  
If you are exhausted, you will be removed from the low candidates of the frequency of use.

3.3.4. Recursive Dictionary Registration

While entering in the Dictionary Registration window, you can try more dictionaries.

For example, let's convert "Ryo-shiraku".  
The dictionaries will be opened as the candidate is specified.  
Then, first convert "Ryoshi".

\| \|                        \| \|  
\|+--------------------------+\|  
\|\|Ryosurikigaku \[Register Dictionary\] \|\|  
\|\|                          \|\|  
\|\|▽ fisherman ▽\< \|\|  
\|\|                           \|\|  
\|\| \[Change/Next\] decision \[Previous\] cancellation\|  
\|+--------------------------+\|  
\| \|                        \| \|

However, there is no "Ryoshi" candidate, so the "Ryoushi" dictionaries registration window is  
Open. Then, first register "quantity".

\| \|                        \| \|  
\|+--------------------------+\|  
\|\|Ryosurikigaku \[Register Dictionary\] \|\|  
\|+--------------------------+\|  
\|\|Ryoshi \|  
\|\|                          \|\|  
\|\| quantum \< \|\|  
\|\|    ^                        \|\|  
\|\| \[Change/Next\] decision \[Previous\] cancellation\|  
\|+--------------------------+\|  
\| \|                        \| \|

"Quantum" is registered, "Quanternator" is entered in the first dictionaries registration window.  
Enter "Mechanics" and register "Quantum Mechanics".

\| \|                        \| \|  
\|+--------------------------+\|  
\|\|Ryosurikigaku \[Register Dictionary\] \|\|  
\|\|                          \|\|  
\|\| quantum \< \|\|  
\|\|    ^                        \|\|

\| \|                        \| \|  
\|+--------------------------+\|  
\|\|Ryosurikigaku \[Register Dictionary\] \|\|  
\|\|                          \|\|  
\|\| quantum mechanics \< \|\|  
\|\|        ^                      \|\|

\+----------------------------+  
\| +------------------------+ \|  
\| \| quantum mechanics  \| \|  
\| \|     ^                    \| \|

3.3.5. Delete the candidates registered

Press Y2 to, Candidates displayed  
You can remove it from the dictionaries.  
The edit guide will appear as "Delete".

However, you can cancel only the candidates registered in the user dictionaries,  
You can not cancel the candidates that were originally registered.

3.3.6. Save user dictionaries

When the end of the US 7note, /ram0/regg.dat file contains the contents of the user dictionaries  
The frequency information of the conversion candidate is saved.

4. Operation menu

Press START key on the basic screen, and the following menu will appear.

+- Menu +  
	\|     \|  
\|→Paste  
\| Scope\|  
\|  Save  \|  
\| End \|  
	\|        \|  
	\+-----+

In Section 2.1, the end was used. Here, you can see other items.

4.1. Range specification

This mode will be the range specified mode. In this mode, the area specified in the range is  
highlighted.  
When you press START key when this mode, the following menus are represented.

+-Regional editing +  
	\|     \|  
\|Copy \|  
\| Cut-off\|  
\| Deletion \|  
	\|       \|  
	\+-----+

Each of them, perform the following actions, and ending the range specified mode.

Copy  
Copy the specified range to the cut buffer (primary recessation area on memory).

Cutting  
After copying the specified range to the cut buffer, delete the range.

Delete  
Removes the specified range. The contents of the cut buffer are not changed.

Press B to, ending the range specification mode without any.

4.2. Affixing

Insert the contents of the cut buffer into the cursor position.

4.3. Save

Save text overwrite to files.

4.4. Exit

Close  
If you have any changes after saving last, you will be asked if you save and then finish.

5. Final notes

The current U.S. 7note is not functional as a text editor, but it is not functional.  
In the future, we will be adding the following features. We will be planning to do so.

· Decent file access  
Select from the File Selection menu or open, or save with an alias.

· Search/Replace  
It will be a regular expression.

· Multi-buffer/Multi-window  
Multi-windows don’t seem like you’re. It’s too narrow.

· Multiple kanji codes/line codes  
Automatic recognition is a bit too good.

· Display by 12~16 dot font  
The kanji conversion is tough in Erisa. Tachibana, I want you to be a town. Even the ROM capacity is.

· Speed up drawing  
Now I'm clear and I'm pulling it.

· RECENT INDENT  
A wise man to undented properly in blank lines, and to no navi wind.

· Single Kanji Conversion Function  
Super Kanji Search Tool is like a great.

· Script Language  
The name of the language is "Sake".

· Real / Tent  
Do you have file format?

<a id="ksnotetr2-tool-readme-euc-txt"></a>

### ksnoteTR2/tool/README.EUC.txt

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Kome7 Note TR2  /  README.EUC.txt  
English reference translation  /  WWGP 2001-158

ReasonableEgg Tools

1)dicconv.c Dictionary Conversion Filter  
Please convert the dictionaries for the src to SJIS by sif.  
Output the result to the standard output.  
Note that you will spit binary

2)printdic.c Dictionary Dump Tool for Regg  
3)reggdump.c Regg User Dictionary Dump Tool

The first one is not allowed to be published because the first one is GPL.  
Other is omake.

Verify the operation with FreeBSD3.x.  
Since binary is handled by standard input and output, it is moving in DOS.

---

[← WWGP catalogue](../README.md)
