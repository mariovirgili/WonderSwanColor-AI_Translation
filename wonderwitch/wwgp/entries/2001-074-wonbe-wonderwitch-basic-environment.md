# WONBE — WonderWitch BASIC Environment

**WonderWitch Grand Prix 2001, entry No. 74**

Akira Kawamata, with the PLAY statement by Hirotaka JOE Ohkubo

> A BASIC environment for WonderWitch with a serial connection for interacting with the handheld.

*Open · 1 FX*

## Download from Qute (original archive)

- [wwgp2001\_wonbe.LZH](http://wwgp.qute.co.jp/2001/entry/00074/wwgp2001_wonbe.LZH) — Original package · 84.6 KiB

### Individual WonderWitch files (1)

A single FX file may need other resources. The original package keeps the files together.

- [wwgp2001\_wonbe/wonbe006/wonbe.fx](http://wwgp.qute.co.jp/2001/entry/00074/wwgp2001_wonbe/wonbe006/wonbe.fx) — FX · 15.0 KiB

### More from Qute (1)

- [wwgp2001\_wonbe/readme.txt](http://wwgp.qute.co.jp/2001/entry/00074/wwgp2001_wonbe/readme.txt) — Original document · 2.3 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| wwgp2001\_wonbe.LZH | `4f0b518ef4cb789f373894d8c7c89a67cfe56370edae3c6766029099282baf7a` |
| wonbe.fx | `387b207df0bab35741569919e2f2fc98413bd1a72e64c6ed63488fc60486e7bb` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part B](http://wwgp.qute.co.jp/2001/entry2001b.zip)

## English reading copies

- [wwgp2001\_wonbe/readme.txt](#wwgp2001-wonbe-readme-txt)
- [wwgp2001\_wonbe/wonbe006/wonbe.txt](#wwgp2001-wonbe-wonbe006-wonbe-txt)

<a id="wwgp2001-wonbe-readme-txt"></a>

### wwgp2001\_wonbe/readme.txt

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00074/wwgp2001_wonbe/readme.txt) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

WONBE — WonderWitch BASIC Environment  /  readme.txt  
English reference translation  /  WWGP 2001-74

WWGP2001 Application documents

Title:  
WONBE — WonderWitch BASIC Environment

About the author:  
PID Corporation Akira Kawamata (autumn@piedey.co.jp)  
Hirotaka JOE Ohkubo (ohkubo@ist.aichi-pu.ac.jp)

How to use:

•Setup  
· Transfer one bee (fonbe.fx) to WonderWitch with TransMagic etc.  
· Turn off the connection such as TransMagic, start the procedureless communication of 38400bps from the communication software  
· Run WonderWitch  
· Press Y2 on the entrance menu screen  
· On the communication software, the name of the one is displayed, and it is "\*Ready"  
· Now you are ready  
· print "hello!" Take the return and hit the WonderWitch screen. If the character is out, it is normal.

• Run developed programs  
· Run WonderWitch  
· Select the file you want to run on the entrance menu screen and press A button

\* The details of the language specification are described in wonbe.txt.

System requirements:  
· Development time  
WonderWitch cartridge and serial cable. PC with a communication software capable of 38400bps no-step communication.  
· Execution-time  
Only the WonderWitch cartridge that contains the program that I executed with one bee

kinou kishu ( WonderSwan, WonderSwan Color, PC, etc.) :  
WonderSwan and WonderSwan Color  
(Color-compatible functions are only available for WonderSwan Color)

OS version:  
FreyaOS 1.10

Other information:  
There is also an interpreter that can be run on Win32, but it does not include the features that depend on WonderWitch. If you remove those functions, you can also bring them to WonderWitch after developing on Win32.

Concept:  
Tiny B.C. B: 2K bytes of B: 2C interpreter in the era of nostalgia. And, programming to lower the hards of WonderWitch that is unusually high in difficulty.

Highlights:  
Because the dead tree also applies to the mountain's bustling, there is no particular appeal point.

Technical notes:  
To minimize the size of the processing system, Tiny B-C syntax was significantly introduced. This made it possible to develop the interpreter body in three days.  
Because there was a little frustration in the execution speed, we have put the translation function into the middle language. For this reason, internal structure is somewhat more complex than Tiny B.C.  
For the interpreter that works on the actual machine, the process is substantial. When you connect the terminal, you can interrupt anywhere during the execution, and know the value of the variable at that time.  
In development, initially, I used Turbo-C 2.0, but I use Visual C++ 1.5 (as command line compiler in C language) from the middle. For this reason, we developed a new startup code.

End

<a id="wwgp2001-wonbe-wonbe006-wonbe-txt"></a>

### wwgp2001\_wonbe/wonbe006/wonbe.txt

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

WONBE — WonderWitch BASIC Environment  /  wonbe.txt  
English reference translation  /  WWGP 2001-74

WONBE — WonderWitch BASIC Environment  
Manual Ver 0.06  
January 29, 2001  
P-Day Co., Ltd.  
river tesshou  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;This software is distributed under GNU General Public License

• What is this?  
Onebe is a small BASIC interpreter that can be used on WonderWitch.  
All functions on WonderWitch operate, operate with the general communication software connected via the serial cable. If you run a program that has been installed, you will not need a serial cable or a communication software.  
With the minimal statement (cls,locate,print) that handles WonderWitch text screens, you have a minimal button input function (wait, torrent), and you can write a simple mini game.  
4 colors can be used when using WonderSwan Color.  
While there is also a binary that runs on Win32 for the operation test, this is, and the B-C body is for the operation check.  
The document is a little difficult to see, and I hope that you will make something that is easy to be involved.

•Requirements  
· Development time  
WonderWitch cartridge and serial cable. PC with a communication software capable of 38400bps no-step communication.  
· Execution-time  
Only the WonderWitch cartridge that contains the program that I executed with one bee

•Setup  
· Transfer one bee (fonbe.fx) to WonderWitch with TransMagic etc.  
· Turn off the connection such as TransMagic, start the procedureless communication of 38400bps from the communication software  
· Run WonderWitch  
· Press Y2 on the entrance menu screen  
· On the communication software, the name of the one is displayed, and it is "\*Ready"  
· Now you are ready  
· print "hello!" Take the return and hit the WonderWitch screen. If the character is out, it is normal.

• Run developed programs  
· Run WonderWitch  
· Select the file you want to run on the entrance menu screen and press A button

• Overview of development environment  
You can use the normal line number-based editor.  
After the line number is followed, enter a line and press return.  
Enter the line number and press return to delete the line.  
Entering an instruction without a line number will be executed immediately.  
You can only use one character delete by backspace. Copy and paste to the editor on the host from the communication software, edit on the editor, and paste it into the communication software and send it to one. However, because flow control is free, when multiple lines are put together, the character falls. Please do the laying in one line. The program is a valid means to edit on the host and send it to TransMagic in advance.  
You can't save the file with save command even if you create a program of 2K bytes or more. After running the list command, please save it on host by COMY&PASTE on the communication software.  
While running, you can always go back to interactive mode with START. After that, you can continue running with cont statements.  
If you can't translate to intermediate language, you will get an error immediately after input.

• Language Overview  
It is a very light BASIC language.  
Has a syntax similar to Tiny B.C.  
The data type is only 16bit integer with a signed code.  
The constant can be described in the decimal or 0x0000~0xffffff. -32768 can be remembered in variables, but not in source. (Please write it like-32767-1)  
There are 26 variables in the upper case of A~Z as a global variable.  
As a local variable, there are 26 small-case characters of a~z. The local variable is assigned a new area when the gosub statement is executed, and the area before the gosub is returned when the return statement is executed.  
Only one-dimensional array of @ (index) variables can be used. The size is equivalent to the remaining size of the program memory area (48K bytes). Index starts from 0. (e.g. for i=0 to 9:print @(i):  
The operator priority is "single-of-contribution operators\> \*/ \> +- \> comparison operators \> and,or,xor". (All operators described in \< and\> and =)  
The calculation order can be explicitly changed using parentheses ().  
Overflow, there is no underflow check. Overflow is ignored. However zero deduction will be error.  
All keywords such as statements are written in lowercase letters. Even if you use uppercase letters, it will be lowercase.

• List of statements

Variable = expression  
The expression is assigned to the variable. The let keyword is not supported.  
Example : a=b+c

if expression then statement column  
If the expression is not 0, execute a statement column. If 0, continue to execute from the following line. Otherwise, there is no else.  
Example : if (a=0) and (b=1)

print \[string \_ expression \_ chr\], \_ \_  
Displays the character from the current cursor position on the text screen of WonderWitch.  
There is no blank character before and after the expression.  
chr(expression) shows the value of the expression as the character code.  
You can see all characters in WonderWitch's character generator because control code is not handled.  
The decisive character; does nothing., proceeds the cursor to the tab stop position.  
The end of the print statement is; or, if it is finished with, it will not be recurred.  
Example: print "Result=",chr(34);1+2;chr(34)

find expression,expression  
Set the current cursor position on the text screen of WonderWitch. The argument is x,y.  
Example: find 10,10

cls  
Erase WonderWitch text screen.  
Example: Cls

goto expression  
Jump to the line number of the expression. The computation type goto statement is possible. In other words, if goto A\*100 is used, the first one is 100th line. When 2 is 200th line jumps.  
Example: goto 100

gosub expression  
Stacks the current position and local variables, jump to the line number of the expression. You can gosub the same as goto.  
Stacks are up to 8 levels with for.  
Example: gosub 100

return  
Get the information that gosub has been stacked up, and return the process there. The local variable also returns.  
Example : return

for variable = expression to expression  
for variable = expression to expression step expression  
Repeat until static while changing the value of the variable.  
The value of the last variable does not match the end value, and if the end value + step value is overflowed, it may be infinite looping. Be careful not to specify such value.  
Example: for i=0 to 10 step 2

next  
Repeat the action back to the position of the for statement. If the condition specified in the for statement is met, the next action will proceed. After next, write the variable name and error.  
Example : next

end  
ending the program.

break  
Temporarily interrupts execution at its position. You can continue running with cont statements.

rem string  
'string  
Write a comment. Behind: can not keep a statement.  
Example: rem This is a test program.  
Example: 'This expression defines the coordinates

new  
Erase the program on memory.

list \[Line number\] \[-\] \[Line number)  
Lists the program of the line number of the specified range. All omitted lists all lines.

run  
run expression  
run string  
execute program. The variables and stacks are cleared before it.  
run starts with the program on memory. The run expression is from the line number of the expression. The run string reads the file of the string and executes it.  
Example: run  
Example: run 100  
Example : run "test.wb"

cont  
Restart execution from break statement or starting point that is stopped by break button.

save String  
Saves the program in memory as a file name. It is not an internal representation but a text format.  
Currently, the file system of WonderWitch cannot be saved in more than 2K bytes. Send a list to your terminal by using the list command and save it by copy & pastee.  
Example : save "hello.wb"

load String  
Import the program from the file as a file name. You can read the text format, and the line break is available either CRLF or LF. If there is a line that cannot be translated into the middle language, the reading will be interrupted. If you use the program during the run, the execution will be interrupted.  
Example : load "hello.wb"

merge string  
Mix the program on the file into the program on memory. The same line number line is preferred by the reader. If there is a line that cannot be translated into the middle language, the reading will be interrupted. If you use the program during the run, the execution will be interrupted.  
Example : load "merge.wb"

randomize expression  
Specify the initial value of the random number. If you do not use this, the random number will be changed in the same order. The argument is the best option if you specify the system variable tick.  
Example : idle

exit  
Go back to the OS.

debug \[string \_ expression \_ chr\], \_...  
Print statement is equivalent to the same but sends to serial port instead of the WonderWitch screen. This is a feature that can not be used if it is executed alone.

waitvb expression  
Wait for the VBLANK only. The break by the START button is not accepted while waiting, so the value that can be specified is limited to 750. If you specify a value exceeding 750, it will be an error.  
Example: waitvb 75

files  
Sends a list of files in the current directory to serial port. This is a feature that is not available when running alone.

play string  
Play the argument string as MML. See How to enable the play statement to be available.  
Example: play "cde"

poke, expression  
Offset the first expression, without seeing the second expression as a value, performs a single-byte memory writing to the system variable defseg segment.  
Win32 version does not work.  
Note: Since the segment of seg is flash memory, it can not be written in poke.

call expression  
Offset expressions and see, perform machine-level sabultin call (FAR) on the segment of the system variable defseg. AX, BX, CX, DX, SI, DI, DS, and ES are set to each register before calling. The register state after return is saved in the system variable AX, BX, CX, DX, SI, DI, ES. (Note: DS is not returned)  
Win32 version does not work.

int expression  
The expression is considered as interrupt number, and the machine language level system interrupt (int) is performed. You can call WonderWitch's BIOS. AX, BX, CX, DX, SI, DI, DS, and ES are set to each register before calling. The register state after return is saved in the system variable AX, BX, CX, DX, SI, DI, ES. (Note: DS is not returned)  
Win32 version does not work.

tron  
Turn on the trace mode. Once you enter the trace mode, each time you start to run a new line, send the line number to the console to return.

troff  
Turn off the trace mode.

colormode expression  
Set the color mode. Only use with WonderSwan Color.  
The expression method is as follows.  
0x00 mono  
0x80 4 color mode  
0xC0 16 color mode (can be set, but can not be drawn from one function)  
0xE0 16 colors PACKED mode (can be set, but can not be drawn from one function)  
Win32 version does not work.

color expression, expression  
Specifies the color of the character to be drawn. The first expression is the index of the foreground, the second expression is the background color index. Each, can be specified only 0~3.  
The initial state at the start of the execution is equivalent to color 3,0.  
Win32 version does not work.

palette, expression, expression  
Specify the palette. Specify the index of the palette (0~3) that the first expression sets. The second to fourth expressions are respectively, and the values are shown as R,G, and B. R,G,B values are 0~15.  
Win32 version does not work.  
Example: palette 0,15,0,0

• 2 operators  
&nbsp;+ - \* / \< \> = \<= \>= \<\> and or xor

• Monadic operator  
&nbsp;- not

• Function

rnd  
Returns the random number range from 0 to Express-1.

abs  
Returns absolute value of the expression.

varptr(variable)  
Returns the offset of the specified variable.  
Win32 version does not work.

varseg (variable)  
Returns the segment of the specified variable.  
Win32 version does not work.

TYPE  
Offset expressions and no expressions, perform 1-byte memory reading from the system variable defseg segment.  
Win32 version does not work.

• System parameters (readable and writeable)

ax,bx,cx,dx,si,di,ds,es  
Use to disable register values when using call and int statements, or to save register values after return.

defseg  
The value of the segment is preserved by the poke,call statement. The initial value is dseg.

• System variables (read only)

scan  
Check the button state of WonderSwan and return it as one integer. By taking the system variable and then starting with SCAN\_, you can determine which button is pressed. The START button will be interrupted, so this can not be handled.

wait  
Wait until the button of WonderSwan is pressed, return the state as a single integer. By taking the system variable starting with SCAN\_ and then you can determine which button is pressed. The START button will be interrupted, so this can not be handled.

scan\_a  
scan\_b  
scan\_x1  
scan\_x2  
scan\_x3  
scan\_x4  
scan\_y1  
scan\_y2  
scan\_y3  
scan\_y4  
Returns a constant that indicates the mask value of each button.  
To check if the A button is pressed, write it as shown below.  
Example : if scan and scna\_a then print " A button is pressed"

tick  
Returns the tick of the system timer. However, the tick value of the zip code is 32bit integer without a sign, and it is necessary to note that the 16bit sign is integer. The bits that have been removed are thrown away.

dseg  
Returns the value of the DS segment register running. All the variables and intermediate language codes for the one-be program are in this segment.  
Win32 version does not work.

cseg  
Returns the value of the CS segment register running. The program of one-be-a-one is in this segment.  
Win32 version does not work.

sseg  
Returns the value of the running SS segment register. The machine word stack is in this segment.  
Win32 version does not work.

hardarch  
WonderSwan is the color model. If you use mono- WonderSwan, it will be 0. WonderSwan Color will be 1.  
Win32 version does not work.

• File storage  
The source fill of the one-bey should be the filename that ends with ".wb". The commands such as load can be read regardless of the extension, but only the file name that ends with "wb".

• How to register a play statement  
Please transfer sound.il to /rom0. This file is not played by using the play statement. If sound.il is not available, the program will be executed.  
In the Win32 version, you can play MML using dsakura.dll in "Text Music" Sakura" by Kazira flight desk. This software is available from http://www.text2music.com/. dsakura.dll is a directory that is passed through the environment variable path. The required file is only DLL. If dsakura.dll is not available, the program will be executed. Note that the MML specification is not completely the same. In Win32, the file $$.mid is generated in the current directory when the play statement is executed. You can delete it after the execution.

• Distribution Rules  
This version is based on the GNU General Public License (GPL). \[http://www.gnu.org/\]  
In short, anyone, is that you can use it for any purpose. However, you should not sell this software. source code must be published. It is possible to record in the product, but it is not prevented that the user of this software is free to copy and distribute.  
As of December 2000, source code is managed by autumn@piedey.co.jp. If you give us feedback on the fixes of the beneficial source code, we will reflect it in this source tree.

• Digression  
Onebey, I was Kawamata, which was made with a feeling of appreciation and deterioration to the 20th century. In other words, for me, the case that I met a microcomputer/PC is the biggest event in the 20th century, and there is a big role of the ultra-small interpreter languages, Tiny B, 4C, VTL, GAME, TL/1 left a big impression in me. And, at that time, I wanted to make the program language myself, and I was doing a hard research, and it is also true. After all, we developed several toy languages. I made a practical language if necessary. We also made a small integer type interpreter to increase memory efficiency when transplanting ENIX’s TOKYO Nampa Street from FM-7 to PC-8801. However, the world of his own language with AZAS, the development system for Z-80, which eventually contains the smell of structured assembler, has reached the end of the station. At this point, obviously, there was no meaning to develop a language like Tiny B To get the required performance, the development of the asenbra level was essential. I’ve made it, but I’ve never made it. And, as the age shifts to 16bit, I also stop using my own language, and now I use the good existing processing system. TYPE: TYPE : TYPICA : TITAN : TESTER : THAI : TURBO PASCAL 3.0, TURBO C 1.5~2.0, MS-C 6.0~, TYPICAL B : 1.0~, J: TYP : TAIWAN : SHA : TESTIMONIAL : CHEMICAL : HONDA : : STATICAL : 1.27~, TURB : PIANO : SIGN. However, when I look back at the end of the 20th century, I remembered Tiny B.C, which I had a dream in the boyhood that I did not know right or left. So, this is the 20th century itself for me, and I made it with the feeling.  
In such a case, this is a certain generation. I think that I can not understand one-be-be-to-one for this generation. The BASIC installed in MSX is a super high-performance large BASIC, and the generation is completely different from Tiny B.C. Even if you are a generation that can go back to PC-8801 or FM-7, you will not know yet. After all, to understand this, before the PC is called a PC, called a microcomputer, the board that is fit in the case must be back to the era when the sold out in the state of peeling. In other words, such a era, if you try to get something, you will say that this one is to be a handcrafted element and to the Roman of the normal era. And, as a foundation that is appropriate for recreating the romantic, WonderWitch products appeared in this era, I think it is a strange edge.  
That’s why I want to say to one user. I will share this romantic. In other words, I want to change the process. To ensure that you can use it as you like, the source is in GPL.

• Included One-Bee program  
▼ Demo  
colordemo.wb  
Color function demo (for WonderSwan Color only)  
Game  
ctb.wb  
Falling-block puzzle game  
janken.wb  
Jenken Game  
shoot.wb  
Shooting game  
star.wb  
STAR TREK Wind Game "STAR WITCH" (See included star.txt)  
Please refer to how to write your resume.  
Test  
test.wb  
Easy interpreter operation test  
testcall.wb  
Call statement behavior test  
testcont.wb  
Cont statement behavior test  
testfor.wb  
For statement behavior test  
testgosub.wb  
Gosub statement behavior test  
testif.wb  
If statement behavior test  
testint.wb  
Int statement behavior test  
testlocate.wb  
The behavior test of the locate statement  
testlongloop.wb  
Stop testing by START key  
testpeekpoke.wb  
Testing of the sek function poke statement

• Change log

January 29, 2001 Ver 0.06  
· Migrate to WonderSwan Color Development Kit  
· Added colormode, palette, color statement, hardarch system variable  
· Add a meeting to the document

December 10, 2000 Ver Orientation  
· Use the merge play statement with Hirotaka JOE Ohkubo's difference (0.04j4) (sound.il required)  
·? to be considered as keyword debug  
· Allows goto omitted if then value is decimal integer  
· Adding machine language related functions  
· Add tron/troff command (show execution line number)

12 November 2000 Ver 0.04  
· If you try to delete a line number containing 0x0d, such as 13, the program took a broken bug  
· Change processing system from Turbo C2.0 to Visual C++ 1.51  
· Greatly improve loading speed  
· Entrance menu only shows.wb  
· Adds the star WITCH (star.wb, star.txt)

November 7, 2000 Ver 0.03  
· Priority of operators Single-parallel operators \> \*/ \> +- \> Compare operators \> and,or,xor  
· Changed the value from 1 to 1 when the comparison operator is established  
· Change the prompt to OK  
· Fix bugs that negative numbers were output as positive numbers in print/debug  
· Changed to loop escape with Colt even if for end  
Nov 7, 2000 Ver 0.02 scan\_XX took a bug that does not work  
6 November 2000 Ver Orientation First Version

• Contact  
PID Corporation http://www.piedey.co.jp/  
river mata aki time @piedey.co.jp \[autumn@piedey.co.jp\]

End

---

[← WWGP catalogue](../README.md)
