# WONBE 2 — Greyhound

**WonderWitch Grand Prix 2002, entry No. 72**

Akira Kawamata (P.D. Inc.) · Programming language and development environment

> A programming environment and runtime with examples in the WONBE language.

*Tools · 1 FX*

## Download from Qute (original archive)

- [grayhound001.LZH](http://wwgp.qute.co.jp/2002/entry/00072/grayhound001.LZH) — Original package · 150.8 KiB

### Individual WonderWitch files (1)

A single FX file may need other resources. The original package keeps the files together.

- [grayhound001/GRAYRUN.FX](http://wwgp.qute.co.jp/2002/entry/00072/grayhound001/grayrun.fx) — FX · 9.7 KiB

### More from Qute (1)

- [grayhound001/README.TXT](http://wwgp.qute.co.jp/2002/entry/00072/grayhound001/readme.txt) — Original document · 2.0 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| grayhound001.LZH | `c762a337a962e98a7eb372286166b5b35675d7aac6ee6a0c5f6669d6c5a791b6` |
| GRAYRUN.FX | `1f258c5a4ddded03df13f252e18bc684b2f1c888db54eea88531d2de4aa84f8b` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2002/allworks.htm)
- [Collection ZIP · 2002 · Tools](http://wwgp.qute.co.jp/2002/entry/wwgp2002_tool_entry.zip)

## English reading copies

- [grayhound001/README.TXT](#grayhound001-readme-txt)
- [grayhound001/Greyhound-quick-start.HTML](#grayhound001-greyhound-quick-start-html)
- [grayhound001/GRAYHOUND.TXT](#grayhound001-grayhound-txt)

<a id="grayhound001-readme-txt"></a>

### grayhound001/README.TXT

[Original on Qute](http://wwgp.qute.co.jp/2002/entry/00072/grayhound001/readme.txt) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

WONBE 2 — Greyhound  /  README.TXT  
English reference translation  /  WWGP 2002-72

Title  
WONBE 2 — Greyhound

Genre  
Programming language and development environment

About the author  
Name: Akira Kawamata (P&D Co., Ltd.)

Email \*  
autumn@piedey.co.jp

Website \*  
http://www.piedey.co.jp/

Other information \*

How to use  
"grayhoud.txt" is a simple introduction to "grayhound simple introduction.html"

System requirements  
Runtime: Wonders One, WonderSwan Color  
.NET Framework (Windows 2000/XP recommended)

OS version  
FreyaOS 1.6.1 beta1 or higher

Other information \*

Concept \*  
One-button Run. Click to execute the transfer once you wrote the source.

Highlights \*  
If you think that you enjoy WonderWitch as a hobby, you will think that the current C compiler, TransMagic, FreyaOS environment is too busy. I did not care about the transfer software or FreyaOS mode, and I did not worry if my software is already running. I wrote the source and tried to create a run environment by clicking one.  
Also, you don’t need to know command line or make knowledge. Once you write a source on the GUI-based integrated development environment on your PC, you can run it as it is.

Technical notes \*  
The program on WonderWitch side is compiler of Visual C++ 1.5. (Source is C++ instead of C++)  
PC is defined in C# and is intended to execute on.NET Framework. C# and.NET Framework are the most productive. It was a shorter time than writing in C/C++. In the near future, we thought that there is no need for special procedures when using this software when it is used in most of Windows based PCs. However, even now, I think that there is no problem because it is easy to install.NET Framework with Windows Update function.  
Language specifications, but mainly aiming for Visual Basic-like structuralization BASIC, there is no complete compatibility. Compiler is implemented in front of you without using lex, yacc, etc. in lex, syntax analysis. Since the true story is creating a syntax tree, it is easy to implement optimization.  
The current version of Greyhound is, but still at the stage of demonstration of the concept, we think that it is necessary to step further into full-fledged use, the cut for expansion is prepared in the source.

End

<a id="grayhound001-greyhound-quick-start-html"></a>

### grayhound001/Greyhound-quick-start.HTML

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Greyhound Simple Introduction  
Greyhound Simple Introduction  
First, let’s start Greyhound Runtime on WonderWitch. This is to start.  
Then, it will be displayed as shown below, but this step will not operate at all. This is for running the program created by PC-free.  
Now, let’s open the integrated development environment on the PC side. Launch grayide.exe and go to the top, you will see the following.  
Next, select New Project from File menu. Then, the following window will appear.  
Create a new folder, tap the appropriate project name, and press Save button.  
When you create a project, you can execute this because the skeleton that displays a string on WonderWitch is automatically generated. Click the red Run button on the toolbar in the integrated development environment. Then, the WonderWitch screen changes as follows.  
This means that the new created program is transferred and executed. To make sure that the transfer and execution are done, let’s rewrite the contents of the string.  
Once again, click the red Run button, you will see below.  
In this way, in Greyhound, you can easily try and error program development by repeating "Re-source and click the RUN button".  
When you finish the greyhound, press the START button. Return to FreyaOS.

<a id="grayhound001-grayhound-txt"></a>

### grayhound001/GRAYHOUND.TXT

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

WONBE 2 — Greyhound  /  GRAYHOUND.TXT  
English reference translation  /  WWGP 2002-72

WONBE 2 — Greyhound  
Manual Ver Orientation  
May 12, 2002  
P-Day Co., Ltd.  
river tesshou

• What is this?  
Greyhound is a development environment for FinderWitch that provides one-button Run functionality. shimasu  .  A micro-small BASIC processing system that supports structured syntax, integrated development environment, and is composed of runtime interpreter. Use PC and WonderSwan with serial cables and operate on all PCs except for target program operations. Click the Run button on the toolbar of the integrated development environment, compile to the middle code, transfer to WonderWitch cartridge, and start the program automatically. PC-side software is written in C#, and is running on.NET Framework.  
The name is one-be-be-column, but the software is not developed but it is a new one-be.

•Requirements  
· Development time  
WonderWitch cartridge and serial cable, PC with.NET Framework installed. (Note:.NET Framework can be installed by running Windows Update from Windows PC)  
Please connect the silal cable to the COM1 port of your PC. (This is the current version of the limitations)

· Execution-time  
Greyhound Runtime, autorun.ghr, Sound.IL, only the WonderWitch cartridge that contains the program you want to run

Note: FreyaOS requires 1.1.6 beta1 or higher. This is older OS, which will soon become unstable.

•Setup  
Transfer the following files to WonderWitch with TransMagic.  
· Greyhound Runtime (grayrun.fx)  
· Entrance menu (autorun.ghr)  
Sound.IL (included with WonderWitch)  
· Operational confirmation program (hello.ghr) (Note: if necessary)  
After the transfer, the transfer software such as TransMagic will be ending. (The grayhound integrated development environment will not be available if it is not finished)  
Launch Greyhound Runtime on WonderWitch, on PC, launch grayide.exe. (requires wonbe2.dll and \*.wb2l files in the same directory as grayide.exe. Also, on the default security settings, run from local hard disk)  
Please see "Gray Hound Simple Introduction" for the operation after this.

• Run developed programs  
· Run Greyhound on WonderWitch  
· Select the file you want to run on the entrance menu screen and press A button

• Overview of development environment  
The integrated development environment can have multiple child windows inside, in MDI format. Normally, one project window and one or more source windows are operated separately. In the Project window, specify the file belonging to the project, and specify the library to reference. In the source window, edit the source code.  
Run button on the toolbar compiles to the middle code, transfers to WonderWitch, and runs continuously three functions of the start of execution. Transfer and run only works in the state where Greyhound Runtime is running on WonderWitch.

• Language Overview  
A very light structured BASIC language is a horror.  
The data type is only 16bit integer with a signed code.  
Constants can be described in the decimal of -32767~32767 or in the decreasing number of &h0000~&hffff. -32768 can be remembered in variables, but not in source. (Please write as -32767-1) The variable contains local and global variables.  
The array can only be declared in one dimension. The array character is written by \[\].  
The operator priority is "single-of-contribution operators\> \*/ \> +- \> comparison operators \> and,or,xor". (All operators described in \< and\> and =)  
The calculation order can be explicitly changed using parentheses ().  
Overflow, there is no underflow check. Overflow is ignored. However zero deduction will be error.  
The case of keywords is not distinguished but usually use lowercases.

• Differences with Visual Basic  
The syntax is somewhat similar to Visual Basic, but some are different.  
end sub and end function, do not put blanks, endsub, endfunction.  
No data type distinction is available. Variable declarations are described as dim a, and can not be specified as integers like dim a as integer. byval, byref Always passable.  
String has the value of the first address of the string.  
If the corresponding endif is always required. The "if" then statement must be "if" and "if"  
When calling sub, the parentheses surrounding the entire argument are always necessary. That is, instead of a 1,2,3, a(1,2,3).  
End of line: Symbols are equivalent. All statements are deviated by either end of line or symbol.  
function returns a value in return statement.

• List of statements

sub name ( name,.... ) statement column endsub  
function name ( name,.... ) statement column endfunction  
Defining sub or function. In parentheses, the name of the argument is enumerated by commas. Use return statement to return the value in function.

dim name,.....  
Declaring the name as a variable. If you describe it in sub or function, it will be a local variable. Otherwise it will be global variable.

Name (Argument List)  
Call the name sub.

Variable = expression  
The expression is assigned to the variable. The let keyword is not supported.  
Example : a=b+c

call expression  
Offset expressions and see, perform machine-level sabultin call (FAR) on the segment of the system variable defseg. AX, BX, CX, DX, SI, DI, DS, and ES are set to each register before calling. The register state after return is saved in the system variable AX, BX, CX, DX, SI, DI, ES. (Note: DS is not returned)

debug expression  
debstr expression  
debnl  
This version does not work.

end  
ending the program.

exit sub  
exit function  
exit do  
exit while  
exit for  
Escape from the block of the specified name.

for variable = expression to expression statement column next  
for variable = expression to expression step expression statement column next  
Repeat until static while changing the value of the variable.  
The value of the last variable does not match the end value, and if the end value + step value is overflowed, it may be infinite looping. Be careful not to specify such value.

if expression then statement column endif  
if expression then statement columns else statement column endif  
If the expression is not 0, execute the statement column. If there is an else, execute the following statement column if the condition is unaffected.

int expression  
The expression is considered as interrupt number, and the machine language level system interrupt (int) is performed. You can call WonderWitch's BIOS. AX, BX, CX, DX, SI, DI, DS, and ES are set to each register before calling. The register state after return is saved in the system variable AX, BX, CX, DX, SI, DI, ES. (Note: DS is not returned)

poke, expression  
Offset the first expression, without seeing the second expression as a value, performs a single-byte memory writing to the system variable defseg segment.  
Note: Since the segment of seg is flash memory, it can not be written in poke.

return  
return expression  
ending sub or function. When the function is ending, the expression is the function value.

run string  
Run the specified program. The variables and stacks are cleared before it.

randomize expression  
Specify the initial value of the random number. If you do not use this, the random number will be changed in the same order. The argument is the best option if you specify the system variable tick.

waitvb expression  
Wait for the VBLANK only. The break by the START button is not accepted while waiting, so the value that can be specified is limited to 750. If you specify a value exceeding 750, it will be an error.

do statement column loop  
do statement column until expression  
Repeat execution of statement columns until the expression is established. In loop, it becomes infinite loop.

while expression statement column wend  
Repeat execution of statement columns while expressions are established.

system  
Greyhound Runtime returns to OS.

Play Formula  
Music by Sound.IL

playloop expression  
Performs using Sound.IL. The performance loops.

playstop  
Stop playing.

playfade  
Fade playing.

'string  
Write a comment. (No rem)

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

varseg (variable)  
Returns the segment of the specified variable.

TYPE  
Offset expressions and no expressions, perform 1-byte memory reading from the system variable defseg segment.

scan()  
Check the status of the button of WonderSwan, return as one integer. The START button will be interrupted, so this can not be handled.

wait()  
Wait until the button of WonderSwan is pressed, return that state as a single integer. Since the START button will be interrupted, this can not be handled.

tick()  
Returns the tick of the system timer. However, the tick value of the zip code is 32bit integer without a sign, and it is necessary to note that the 16bit sign is integer. The bits that have been removed are thrown away.

playing()  
Returns whether the performance is performed.

• System parameters (readable and writeable)

ax,bx,cx,dx,si,di,ds,es  
Use to disable register values when using call and int statements, or to save register values after return.

defseg  
The value of the segment is preserved by the poke,call statement. The initial value is dseg.

• System variables (read only)

dseg  
Returns the value of the DS segment register running. All the variables and intermediate language codes for the one-be program are in this segment.

cseg  
Returns the value of the CS segment register running. The program of one-be-a-one is in this segment.

sseg  
Returns the value of the running SS segment register. The machine word stack is in this segment.

• Library  
There are two libraries currently available.

· text\_screen.wb2l  
Call WonderWitch text sss.

· string.wb2l  
Perform simple string processing.

Please see the file for details because each of them is written in the usual Wonbe2 language.

• Distribution Rules  
This software is still developing, to seek opinions of many, distribute freely and use it. However, this does not mean that all future versions are free to distribute. It is not yet determined in the future.  
The software is not guaranteed to be quality. Please use it at the risk of the user.

• Functions that may be added in the future  
· Fly cursor to error position when an error occurs  
· Compiler optimization function  
· Propeller function  
· Background image, sprite Image Simple Editor  
· Various BIOS compatible libraries

• Appendix · BNF Modoki for Wonbe2

program := (sub\|function\|dim)\*  
sub := 'sub' nmtoken '(' \[nmtoken \[',' nmtoken\]\*\] ')' statements 'endsub' statementsep  
function := 'function' nmtoken '(' \[nmtoken \[',' nmtoken\]\*\] ')' statement\* 'endfunction' statementsep  
dim := 'dim' (nmtoken \['(' expr ')'\]) \[ ',' (nmtoken \['(' constexpr ')'\])\*\] statementsep  
statements := \[statement\]\*  
statement := (dim\|let\|call\|debug\|debstr\|debnl\|end\|exit\|for\|if\|int  
		\|poke\|return\|run\|randomize\|waitvb\|do\|while\|system\|callsub  
		\|play\|playloop\|playstop\|playfade  
		\|filesystem\_chdir\|filesystem\_getcwd\|filesystem\_getent)  
callsub := nmtoken '(' \[ expr (',' expr)\* \] ')' statementsep  
let := lval '=' expr statementsep  
call := 'call' expr statementsep  
debug := 'debug' expr statementsep  
debstr := 'debstr' stringexpr statementsep  
debnl := 'debnl' statementsep  
end := 'end' statementsep  
exit := 'exit' ('do'\|'sub'\|'function'\|'for'\|'while') statementsep  
for := 'for' lval '=' expr 'to' expr \['step' expr\] statementsep statements 'next' statementsep  
if := 'if' expr 'then' statementsep? statements \['else' statementsep? statements\] 'endif' statementsep  
int := 'int' expr statementsep  
poke := 'poke' expr ',' expr statementsep  
return := 'return' \[expr\] statementsep  
run := 'run' stringexpr statementsep  
randomize := 'randomize' \[expr\] statementsep  
waitvb := 'waitvb' \[expr\] statementsep  
do := 'do' statements ('loop'\|('until' expr)) statementsep  
while := 'while' expr statementsep statements 'wend' statementsep  
system := 'system' statementsep  
play := 'play' stringexpr statementsep  
playloop := 'playloop' stringexpr statementsep  
playstop := 'playstop' statementsep  
playfade := 'playfade' statementsep  
filesystem\_chdir := 'filesystem\_chdir' stringexpr statementsep  
filesystem\_getcwd := 'filesystem\_getcwd' expr ',' expr statementsep  
filesystem\_getent := 'filesystem\_getent' '(' expr ',' expr ',' expr ')'  
lval := (systemvars\|nmtoken \['\[' expr'\]'\])  
statementsep := (':'\|'\\n')  
expr := expr2 \[('and'\|'or'\|'xor') expr2\]\*  
expr2 := expr3 \[('\<'\|'\>'\|'='\|'\<\>'\|'\<='\|'\>='\|'=\<'\|'=\>') expr3\]\*  
expr3 := expr4 \[('+'\|'-') expr4\]\*  
expr4 := value \[('\*'\|'/'\|'mod') value\]\*  
value := (hexValue\|integerValue\|nmtoken ('\[' expr '\]'\|'(' \[ expr (',' expr)\* \] ')')?\|'(' expr ')'\|'-' value'\|'not' value  
	\|'scan' '(' ')'\|'wait' '(' ')'\|'tick' '(' ')'\|'playing' '(' ')'  
	\|'rnd' '(' expr ')'\|'abs' '(' expr ')'\|'peek' '(' expr ')'  
	\|'varptr' '(' lval ')'\|'varseg' '(' lval ')'  
	\|'filesystem\_nument' '(' expr ')'  
	\|systemvars\|dseg\|cseg\|sseg\|stringconst)  
systemvars := (defseg\|fileerror\|ax\|bx\|cx\|dx\|si\|di\|ds\|es)  
stringexpr := expr

• Change log

May 12, 2002 Ver Orientation  
· First Version

• Contact  
PID Corporation http://www.piedey.co.jp/  
river mata aki time @piedey.co.jp \[autumn@piedey.co.jp\]

End

---

[← WWGP catalogue](../README.md)
