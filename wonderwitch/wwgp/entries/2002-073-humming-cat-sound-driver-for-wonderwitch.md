# Humming Cat Sound Driver for WonderWitch

**WonderWitch Grand Prix 2002, entry No. 73**

Hiroyuki Doi · Sound driver and related utilities

> A sound driver with utilities and technical references for creating and playing music.

*Tools · 1 FX · 1 IL · 2 FR*

## Download from Qute (original archive)

- [hcbeta04.lzh](http://wwgp.qute.co.jp/2002/entry/00073/hcbeta04.lzh) — Original package · 147.6 KiB

### Individual WonderWitch files (4)

A single FX file may need other resources. The original package keeps the files together.

- [hcat/Bilder0.fr](http://wwgp.qute.co.jp/2002/entry/00073/hcat/Bilder0.fr) — Resource · 1.0 KiB
- [hcat/hcat.il](http://wwgp.qute.co.jp/2002/entry/00073/hcat/hcat.il) — Library · 10.3 KiB
- [hcat/hcplay.fx](http://wwgp.qute.co.jp/2002/entry/00073/hcat/hcplay.fx) — FX · 8.6 KiB
- [hcat/test.fr](http://wwgp.qute.co.jp/2002/entry/00073/hcat/test.fr) — Resource · 384 B

### More from Qute (1)

- [hcat/README.htm](http://wwgp.qute.co.jp/2002/entry/00073/hcat/README.htm) — Original document · 9.2 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| hcbeta04.lzh | `f2437130e5fdb122c6218566982de8e38b9a6696fe514d67bddc01a2e4d7d5bf` |
| Bilder0.fr | `ee9872d83f76be914bf058ffdfe874561b3bf206dcdc0eff94df3a4a8706dcf7` |
| hcat.il | `aba18302ea6b8e773e5dc758008e26792afa9cd0d191b1418998ae534a96e81c` |
| hcplay.fx | `3b40c52ff74c79c93e1cfa3f998de07c49f65c5ed48a4c3df299ad439b9625ff` |
| test.fr | `caaa07780d20e7832e15b685eb4ed8a0c6577e7c82c91a59b4907b8fbd3c14be` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2002/allworks.htm)
- [Collection ZIP · 2002 · Tools](http://wwgp.qute.co.jp/2002/entry/wwgp2002_tool_entry.zip)

## English reading copies

- [hcat/README.htm](#hcat-readme-htm)
- [hcat/src/readme.txt](#hcat-src-readme-txt)
- [hcat/doc/hcmmlj.htm](#hcat-doc-hcmmlj-htm)
- [hcat/doc/hcplay.htm](#hcat-doc-hcplay-htm)
- [hcat/doc/internal.htm](#hcat-doc-internal-htm)
- [hcat/doc/todo.txt](#hcat-doc-todo-txt)
- [hcat/doc/hcmml.txt](#hcat-doc-hcmml-txt)
- [hcat/doc/command.txt](#hcat-doc-command-txt)
- [hcat/doc/history.txt](#hcat-doc-history-txt)
- [hcat/doc/function.txt](#hcat-doc-function-txt)

<a id="hcat-readme-htm"></a>

### hcat/README.htm

[Original on Qute](http://wwgp.qute.co.jp/2002/entry/00073/hcat/README.htm) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Sound driver 'Humming Cat' for WonderWitch manual  
Witch's Witch  
Humming Cat Sound Driver for WonderWitch  
Copyright (C) 2002 DOI Hiroyuki  
Whole set β release 04 oz Manual  
Netscape4.x is a little bit of display. IE users are free.  
This is a sound driver for WonderWitch. It is V-BLANK interrupt drive in standard.  
Try it out anyway by skipping the front  
Execution environment  
To Assemble/compile Sources  
Handling · Disclaimer  
Acknowledgments  
Contact Us  
Attachment  
Data Player Manual  
Java version MML compiler manual  
Internal materials  
• Precautions  
This sound driver is still beta version. In the future, a significant change in specification is  
It is possible to be done, and in that case the compatibility is not considered.  
Even if a bug occurred due to the specification change, complaint or complaint about it  
Please note that the following is the case.  
• Main Specifications  
V-BLANK interrupt drive  
Shorter sound than interrupt interval (usually 1/75 seconds)  
PCM Voice Not supported (no plans)  
SoundIL compatible  
Decently-like Detune  
Envelops that are not affected by the tempo of the song  
Quick forward · slow playback  
Sources are also available  
Musical maker  
Some of the major features are not implemented (portation/slur/other)  
Some of the major features are not tested (multiple data concurrent performance, priority... around sound effects in short)  
• Terms  
WonderSwan has 4 PCM sound sources.  
WonderWitch's manual (Magical Book) is used to make this channel 1~4  
no bangou de hyouki shiteimasuga  , Humming Cat then  
It is noted as channel 0 to 3. (same as MML for SoundIL)  
For example, in Magical Book, you can use the noise function.  
Channel 4 is used, Humming Cat has channel 3 and  
Please note that.  
• Directory configuration  
data\\  
MML file in sample  
doc\\  
Docs  
hcm\\  
class files required for hcmmlj (Java MML compiler)  
src\\  
Source files  
Bilder0.fr  
sample kyoku no resource file  
hcat.il  
Driver body IL  
HCMML.EXE  
MML Compiler (formerly specification)  
hcmmlj.class  
Java MML Compiler  
hcplay.fx  
Data Player  
README.htm  
Manual (This)  
test.fr  
Configurator file  
• Try  
archive, files in the same directory as this manual  
hcat.il, hcplay.fx to /rom0 directory of WonderWitch dedicated cartridge,  
Please transfer test.fr, Bilder0.fr to /ram0 directory.  
and run the hcat Data Player program.  
Select the file by X1/X3 button.  
When you change to the menu screen, you can use the X1/X3 button to hover the cursor to the "Play" menu.  
Playing begins with the A logo.  
Detailed operation method of data player manual  
See.  
If you want to create a music data, prepare a file that writes MML first,  
Converts to a resource format for playing through MML compiler.  
Currently, the MML compiler of the command line is written in Java, to run  
Java Runtime Environment Required  
Place the prepared MML file in the same directory as hcmmlj.class,  
command line, such as DOS prompt, and then move to that directory  
java hcmmlj test.fr test.mml  
type and execute. test.fr is the resource file that you create, test.mml is  
MML file. You can create the playing data with this.  
How to write MML is MML compiler manual  
See also. Also, for reference, the MML of sample is returned to the data\\ directory.  
sample song (Bilder0.fr), from Musorgsky's "Exhibition Picture"  
"Promenade" (the first song). Just buy the sheet music and beat the beta  
I don’t have any adjustments so I don’ts listen to it too much.  
(The author is not familiar with music, and does not usually hear classical music)  
•Execution environment  
Humming Cat driver body IL(hcat.il), data player(hcplay.fx)  
WonderSwan / WonderSwan Color  
FreyaOS 1.1.5  
MML compiler for Java (hcmmlj.class and hcm\\ directory)  
\* Java runtime environment is required to execute all.class files.  
The author's environment is j2sdk1.4.0, but it may move even in previous versions.  
If you are a shy, try j2sdk1.4.0 (or j2re1.4.0).  
If the Java runtime environment is not available, use command line on DOS / Windows  
MML compiler hcmml.exe to work, but chase up with the latest specifications  
function is very limited because it is not.  
• To assemble/compile sources  
For the development of Humming Cat, the following are the other things in WonderWitch development kit:  
I use software.  
Please keep these software ahead.  
NASM (Netwide Assembler)  
Digital Mars C/C++  
GNU make  
Also, for the developer environment, WonderWitch development kit installation destination is  
D:\\WWitch  
If you have installed a different location, 'WWDIR=D:\\WWitch' in Makefile.dmc  
rewrite the line as appropriate. (By default, it should be C:\\Witch)  
• Handling · Disclaimer  
Humming Cat is freeware. When using, you need to obtain permission or  
No payment is required.  
You can re-publish or reprint it in the archive.  
copyright is not abandoned, or deceive the author, or get the price  
Stop doing.  
In case of other works (including games), some of the archives are included.  
You can only retrieve the files and bundle them.  
You can write documents that use Humming Cat.  
s s o s t o o t s u o r o y o  
If the work you incorporate is for profit, "Aunt game, etc.  
Humming Cat is the main product,  
I'm going to make it "I don't have it."  
However, it is difficult to keep it in the present.  
"Commercial use is also OK for the license document of the RM, but Groonga (NASM Developer) is  
It is written that you may be charged for the price.  
(if the interpretation is not wrong). Also, the licensing form of IM seems to have changed recently  
So, I think it is better to see how to clearly see this.  
If you are embedded in a commercially-purpose work, you will be bound by the Humming Cat author.  
I'm not warned of anything, but I'm saying that I'm warned of it if something happened  
By doing so, we will pass the policy that is not involved.  
We have included source, analyze and modify the source.  
However, please specify the fact when you distribute the modified version.  
For damages caused by using or not using this software,  
The author is not responsible for any of the rights.  
Also, authors can update this software · Bug fixes etc.  
No obligations.  
•Acknowledgments  
Humming Cat's pillars are not yet β versions,  
ryuk, who has advised a lot  
Thank you for your understanding.  
• Author contact  
Web: http://www.ne.jp/asahi/myu/doi-hiro/  
Copyright © 2019 ASAHI-NET. All Rights Reserved. \[doi-hiro@asahi-net.email.ne.jp\]  
• How to set the back  
Humming Cat is a cat that is a witch-sufficient. Maybe brown stripes.  
Witch, the other black cats are also kept. The two are very good.  
(EOF)

<a id="hcat-src-readme-txt"></a>

### hcat/src/readme.txt

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Humming Cat Sound Driver for WonderWitch  /  readme.txt  
English reference translation  /  WWGP 2002-73

For some source compilation, from the library with DMC  
Rebuilt for WonderWitch by removing some objects  
You need a library.

• If you already have such a library  
already libraries containing lmath.obj and rand.obj in sds.lib  
If you are making it, you can use it for the flow.  
See WWitch\\usr\\lib\\libwdmc.lib in Makefile.dmc  
Please address it appropriately so that the lashes are fit.

• If you do not yet make such a library  
1. Set DMC to WWitch\\dm or less, WWitch/dm\\lib\\sds.lib  
Checking  
2. Create a WWitch\\usr\\lib directory  
3. Move to libwdmc directory and execute make  
4. Check libwdmc.lib and run make install

WWitch\\usr\\lib\\libwdmc.lib is created.  
\*GNU make only. Otherwise, you can't execute it with make command.

<a id="hcat-doc-hcmmlj-htm"></a>

### hcat/doc/hcmmlj.htm

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

hcmmlj manual  
Humming Cat Sound Driver for WonderWitch  
Java version MML compiler hcmmlj  
Requirements  
How to use  
MML Format  
•Requirements  
Java Runtime Environment Required. Java interpreter for console version  
Keep checking moving.  
The author's environment is j2sdk1.4.0, but it may move even in previous versions  
j2sdk1.4.0 (or j2re1.4.0)  
Try it in the environment.  
•How to use  
Run from DOS prompts and more.  
java hcmmlj \[\<options\>\] \<target.fr\> \<input.mml\>  
\<target.fr\> returns the resource file name to be output,  
\<input.mml\> specify the MML file name to be entered.  
Specify the extension without omitting.  
\<options\> can specify the following:  
-In : Specify resource ID  
-Fn : Specify the expected interrupt frequency  
-En : Specify the expected envelop interval  
-Sn : Specify the scaling value of the built-in speaker  
-Fn and -En are specified as "assuming" playing environment.  
It is not possible to actually play in the environment of the street. (In the present situation)  
ignore. )  
\*\* Caution \*\*  
Specify the output file name first. This is, with the previous hcmml  
Please note that it is reversed.  
In the future, hcmml.exe (C version) will also be changed in this order.  
java hcmmlj pack.fr input.mml  
compile input.mml and output to pack.fr  
• MML format  
In the MML of Humming Cat, processing is performed for each line.  
No limits.  
Upper case · lower case is not distinguished.  
Spaces and tabs are ignored.  
Types of Lines  
Comment  
Score Data  
Waveform Definition  
Envelop definition  
\=== Type of line ===  
Find the type of line by looking at the beginning of the line.  
The following are:  
\#n  
Track specification (n=0,1,2,3)  
This line shows that the track-n score data (play data) is returned.  
Track N is played on WonderSwan PCM channel N.  
\#pack ...  
Comments on Resource Pack  
Comment on the resource pack.  
\#score n ...  
Score number \[Comments of score\]  
Tap the score number to start writing a new score. Comments are also  
Attached.  
If this line is omitted and started from the track specified line, score number 0  
The score is considered to be the starting.  
@n ...  
Waveform Definition  
Prepare the waveform.  
@An ...  
Volume Envelop Definition  
Tap the volume envelop.  
@Pn ...  
Sound Envelop Definition  
Tap the sonic envelop.  
\=== comment ===  
;(semi-colon) or later, the end of the line is considered as a comment.  
== = Score data ==  
CDEFGAB\[+\|-\]\[n\|%n\]\[.\*\]  
Musical note  
Sounds. CDEFGAB corresponds to Dremi Fasolaci.  
+ sampling and samping, - sampking and stalking.  
The value of the number is specified as the length. For example, C4 is a 4 minute note.  
If you write a number following %, it will be absolute length.  
This is the percentage192 of all notes, which represents the duration of the notes.  
2 minutes note is %96, 4 minutes note is 100%48...  
.(Attachment) Add 1/2 of the volume and the length to the original length. Below,  
We will add 1/4,1/8,1/16... of the original sound length every time the point is increased.  
R\[n\|%n\]\[.\*\]  
Rest  
Leave the specified length only.  
The sound of the previous note is over.  
You can also squeak immediately without having to.  
W\[n\|%n\]\[.\*\]  
Wait (state)  
Wait without just the specified length. The release sound of the previous note  
It will continue to ring as it is if it is not finished.  
Tn  
Tempo (per N=6..1494) (Do not make too much tea)  
Specify the tempo of the song. You can also change it in the song.  
Ln\[.\*\]\|L%n\[.\*\]  
Default Sound Length  
Set the length of the sound when the length specified by the note/rest.  
The default length is 4 (=%48).  
Qn  
onchou hi (n=1...)  
For the duration of the note, specify the ratio of the actual pronuncising time.  
Pronuncising time, will be the continuous time of the N/8.  
On  
Octave(n=1...)  
Specifies the Octave. The default is O4.  
\<\>  
Counter  
Move the Octave. \<In one drop, \>In one raise.  
Vn  
Volume(n=0..15)  
Specifies the volume. The default is V13.  
V~n  
Relative volume (n=-15..15)  
Change volume relatively.  
()  
Relative Volume  
Change the volume relatively. (In one lower, ) rises one.  
Pn  
Panpot(n=-15..0..15)  
Specify the pan pot.  
P~n  
Relative Panpot(n=-30..30)  
Change the pan pot relatively.  
\\n  
Detune(n=-2399..2399)  
Specify the amount of the detune. You can specify it in 1/25 units of the halftone.  
default is 0.  
\* From the limit of the accuracy of the sound source itself, with the specified amount of detune  
Sounds that are actually pronounced may be quite different. (In particular, the treble)  
\\~n  
Relative Detune(n=-4798..4798)  
Relatively change the amount of detune.  
Sn  
Pitch shift(n=-2047..2047)  
Specify the pitch shift amount. Sound BIOS SOUND\_SET\_PITCH  
Give the pitch only this value. What is the amount of \\n detune  
is handled independently.  
S~n  
Relative pitch shift(n=-4094..4094)  
The pitch shift volume is relatively changed.  
@Nn  
Channel 3 noise setting (0..7, no noise with other values)  
Set the noise mode of PCM channel 3.  
@n  
Waveform Switching(n=0..31)  
Switch the waveform.  
@An  
Volume Envelop Switching (n=0..31)  
Switch the volume envelop.  
@Pn  
Switching the tuning envelop (n=0..31)  
Switch the tuning envelop.  
\[n ...\]  
Loop (0 (=infinity)..255 loops, omitted value 2, nested is up to triple)  
Repeat the inside surrounded by \[and\].  
The number of repeated loops will be infinity loop if you specify \[. 0\].  
omit the number of times and is considered twice.  
Loop nesting can be tripled.  
Please put notes (or rest/weight) in the loop.  
Make empty loops and hang drivers.  
/  
Loop Escape  
At the last repeat of the loop, go out of the loop.  
\*When the loop count is one time (I think it is less to use), / command is  
Do not use. Run.  
\*In the above command, the name "relative" is in the loop  
works correctly (relatively).  
The vector move command of \<\> is the sonication when compiling  
It will be fixed. Please be careful if you use it in the loop.  
(So, it is not named "relative Octave". )  
\=== Waveform definition ==  
followed by @n at the beginning, representing sample values of the waveform in the thratile  
(0~9,a~f)32 pieces, orderly.  
\=== Envelop definition ==  
Envelop, over time after the note was pronounced  
This is a function that changes the volume/sound.  
In Humming Cat, the envelop time unit (step) is the tempo of the song or  
It is a certain speed (75 sec) regardless of the performance speed.  
Volume Envelopment is the part within the pronuncising time specified in Qn (main part)  
and, the part between it and the next note (Release)  
ni waka remasu  .  
The difference between the main and release parts is the processing itself.  
No. Pronuncising time ends (key off) and release section  
just migrate to.  
Also, even if the volume is 0, then the envelop that raises the volume  
Please note that the sound will sound again if you tap it.  
The commands used are the same as the score data except for some.  
\*\*Commands that can be used for volume envelops\*\*  
Vn, V~n, (, ), Pn, P~n, Wn, \[n ...\], \|  
Vn, V~n will automatically take one step weight.  
P~n relative pan pot will be -15~15. It will move more  
Please specify two times (though I think that is not much).  
Wn is a processing step unit (1~1023) of the envelop.  
\[n...\] is 0 (infinity) or 2-1023 times.  
\| is a main section/release section.  
\*In the loop, always wait for the time (Vn/V~n/Wn)  
Please put. If not, the driver will hang.  
\*\*Commands that can be used for the pitch envelop \*\*  
\\n, \\~n, Sn, S~n, Wn, \[n ...\]  
\\n, \\~n automatically takes one step weight.  
Wn is a processing step unit (1~1023) of the envelop.  
\[n...\] is 0 (infinity) or 2-1023 times.  
\*In the loop, always wait for the time (\\n/\\~n/Wn)  
Please put. If not, the driver will hang.  
\*Please write the envelop definition in one line.  
The definition across multiple lines is not available now.  
Back

<a id="hcat-doc-hcplay-htm"></a>

### hcat/doc/hcplay.htm

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

hcplay manual  
Humming Cat Sound Driver for WonderWitch  
Dataplayer hcplay  
•How to use  
When you transfer hcplay.fx to WonderSwan, the executable named hcat Data Player  
You can do so, do this.  
File Selection Screen  
If you have two or more resource format files that can be played in the /ram0 directory,  
The file selection screen will appear.  
Select the file you want to play with X1/X3 button, and then select the file you wish to play with A button.  
Also, the screen capture (bmpsaverIL required) is finished with the START button, and the Y2 button is used.  
dekimasu  .  
If you have only one resource file, this screen will be skipped.  
If there is no one, the data player can not start with "No data".  
Menu screen  
You can play and other actions of resource file on the menu screen.  
X1/ X3 button to select menu, X2/ X4 button to change menu item value,  
It is determined by the A button.  
You can also use the START button to finish the screen capture.  
The menu is as follows.  
Play  
......  
Start playing.  
Pause/Continue  
......  
pause. Resume with A button again.  
Stop  
......  
Stop playing.  
Score  
......  
If the resource contains multiple song data, select them.  
After changing the value, the Play will change the Press A to song.  
MasterVol  
......  
Change the master volume.  
Speed  
......  
Change the speed of the performance. 16 is standard, 1 is 1/16 times faster, 256 is 16 times faster.  
Spk\_Scaling  
......  
Set the built-in speaker scaling value.  
If the data player is not activated, the value of the data if the resource file is specified,  
If not, '-' is displayed.  
Quit  
......  
End data player.  
Back

<a id="hcat-doc-internal-htm"></a>

### hcat/doc/internal.htm

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Internal materials  
Humming Cat Sound Driver for WonderWitch  
Internal documents  
Driver and Perience Structure  
Why I made this  
What we do  
Material  
Function Call List  
Resource Pack Format  
Resource Format Score Data  
hcmml.exe manual (formerly specification)  
Revision history  
Driver and Perience Structure  
Sound Driver 'Humming Cat' for WonderWitch  
without tying any functionality into the support library  
I'm taking.  
The connection to interrupt hucks or, resource access parts, etc.  
These parts are tedious or libww.lib  
Since you need to link to the driver, the driver body developed by Assembler  
I thought that it is better to separate the part.  
Humming Cat Support Library is a variety of features of WonderWitch  
Black Cat Library  
It is a little bit of a thing (and it is still a little bit).  
Humming Cat driver is not very easy to use, so  
Normally used through support libraries, special things  
If you want to use the driver, please try it.  
Also, to not connect to interrupt hucks with the driver body  
There is another aim. Humming Cat works normally with V-BLANK,  
For the complaint to the person who has not enough performance accuracy, H-BLANK  
It is designed to connect (but not tested).  
Do it right on the user process side, that is.  
Why I made this  
I saw various web pages related to WonderWitch, "SoundIL is heavy"  
I will see a few things, so "How about if you make a move with V-BLANK if it is?"  
One reason I thought.  
Another thing is that I did not know a little SoundIL by myself, but I am not working / different  
I think that the specification is better, if you make a driver yourself  
I like it because I thought. I think that sla / portagement  
This version is not yet available.  
We will implement it in future version.  
I made a MML compiler for Java version.  
I could not pick up, so I could write it to Java.  
"To support many platforms"  
sing.  
What we do  
β01 version was released at the time, so it was a level that was not so much  
I thought I was doing, but I didn’t do it.  
α ... hcalpha01.lzh  
β ... hcbeta01.lzh  
α is because the file name does not fit 8+3 characters.... For this reason, α level  
(or below) the thing was published as beta.  
slicing, do not throw stones.  
Back

<a id="hcat-doc-todo-txt"></a>

### hcat/doc/todo.txt

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Humming Cat Sound Driver for WonderWitch  /  todo.txt  
English reference translation  /  WWGP 2002-73

\===== hcatIL =====  
• Portage support  
• Slurable  
• Implementing the conduct sequence  
•\_hcat\_set\_driver\_mode added function  
Candidate Envelop mode (key off/slur)  
Envelop Distance  
CS interval  
Built-in speaker/headphone output enable/disable  
Dual interrupt operation mode  
• Initialized routine arrangement  
• Double interrupt prevention mechanism  
• Fuck chain processing (needs unknown)  
• Instruction level optimization

\===== hcmml / hcmmlj =====  
• Loop nesting level check  
• Portage support  
• Supports tie/sler  
•Macro-function

\===== hcplay =====  
• Fully redesigned interface

\===== libbcat(bchcat) =====  
• Unified error code

<a id="hcat-doc-hcmml-txt"></a>

### hcat/doc/hcmml.txt

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Humming Cat Sound Driver for WonderWitch  /  hcmml.txt  
English reference translation  /  WWGP 2002-73

Sound Driver 'Humming Cat' for WonderWitch  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Copyright (C) 2002  DOI Hiroyuki  
MML compiler hcmml

\*\* Caution \*\*  
Currently, hcmml.exe is not compatible with the latest specification of Humming Cat.  
The latest specification is implemented in hcmmlj (Java MML compiler).  
Java runtime environment is required to execute hcmmlj.

•How to use  
Run from DOS prompts and more.  
&nbsp;&nbsp;&nbsp;&nbsp;hcmml \<mml\_file\> \<out\_file\>

\<mml\_file\> contains the MML file name to be entered.  
\<out\_file\> is a resource file name to be output.  
Please specify the file extension correctly.

• MML format  
Humming Cat MML is used for each line. The length of one line is  
Up to 255 bytes (including new lines)  
Upper case · lower case is not distinguished.  
Spaces and tabs are ignored.

\=== Type of line ===  
Find the type of line by looking at the beginning of the line.  
The following are:  
\#n Track specification (n=0,1,2,3)  
The track N score data (play data) is written in this line  
indicates that the track is WonderSwan PCM chant  
Played in Neln.

\=== comment ===  
;(semi-colon) or later, the end of the line is considered as a comment.

\=== Type of Score Data ==  
CDEFGAB\[+\|-\]\[n\|%n\]\[.\*\] Musical note  
Sounds. CDEFGAB corresponds to Dremi Fasolaci.

+ sampling and samping, - sampking and stalking.

The value of the number is specified as the length. For example, C4 is a 4 minute note.

If you write a number following %, it will be absolute length.  
This is the percentage192 of all notes, which represents the duration of the notes.  
2 minutes note is %96, 4 minutes note is 100%48...

.(Attachment) Add 1/2 of the volume and the length to the original length. Below,  
We will add 1/4,1/8,1/16... of the original sound length every time the point is increased.

R\[n\|%n\]\[.\*\] Rest  
Leave the specified length only.  
The sound of the previous note is over.  
You can also squeak immediately without having to.

W\[n\|%n\]\[.\*\] Wait (state)  
Wait without just the specified length. The release sound of the previous note  
It will continue to ring as it is if it is not finished.

Tn Tempo  
Specify the tempo of the song. You can also change it in the song.

Ln\[.\*\]\|L%n\[.\*\] Default Sound Length  
Set the length of the sound when the length specified by the note/rest.  
The default length is 4 (=%48).

On Octave(n=1...)  
Specifies the Octave. The default is O4.

\<\> Counter  
Move the Octave. \<In one drop, \>In one raise.

Vn Volume(n=0..15)  
Specifies the volume. The default is V13.

\\n Detune(n=-2399..2399)  
Specify the amount of the detune. You can specify it in 1/25 units of the halftone.  
default is 0.  
\* From the limit of the accuracy of the sound source itself, with the specified amount of detune  
Sounds that are actually pronounced may be quite different. (In particular, the treble)

Sn Pitch shift(n=-2047..2047)  
Specify the pitch shift amount. Sound BIOS SOUND\_SET\_PITCH  
Give the pitch only this value. What is the amount of \\n detune  
is handled independently.

<a id="hcat-doc-command-txt"></a>

### hcat/doc/command.txt

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Humming Cat Sound Driver for WonderWitch  /  command.txt  
English reference translation  /  WWGP 2002-73

000(00h)-191(bfh) note, closure, wait

/2=000(00h) Rest

/2=001(01h) Wait (state)

/2=002(02h)-95(5fh) Notes (O1D-O8B)

192(c0h)-255(ffh) Control Command

192(c0h) Tempo  
c0 tl th tl:tempo (lower) th:tempo(higher)

193(c1h) Default Length (absolute length)  
c1 le le:Default Length

194(c2h)-202(cah) Sound Length Ratio (0... 5)  
	c2  
	...  
	ca  
203(cbh)-218(dah) Volume(0..15)  
	cb  
	...  
	da  
219(dbh) Relative volume(-15..+15)  
db vo vo: Relative volume  
220(dch) Relative Volume(+1)  
	dc  
221(ddh) Relative Volume(-1)  
	dd

222(deh) Panpot(-15..0..15)  
de pa pa:Pan pot value  
223(dfh) Relative Pan Pot(-30..+30)  
df pa pa:relative pan pot value  
224(e0h) Detune(-2399..2399)  
e0 dl dh dl:Detune (lower) dh:Detune amount (higher)  
225(e1h) Relative Detune(-4798..4798)  
e1 dl dh dl: Relative Detune (lower) dh: Relative Detuning (higher)  
226(e2h) Pitch shift(-2047..2047)  
e2 dl dh dl:shift (lower) dh:shift (higher)  
227(e3h) Relative pitch shift(-4094..4094)  
e3 dl dh dl: Relative shift (lower) dh: Relative shift amount (higher)  
228(e4h)-231(e7h) Slur(1..4 pieces)  
	e4  
	...  
	e7  
232(e8h) Porterment (the length specified flag is used for the N2 side, and the ignores the sampling one side)  
e8 n1 n2 le lx le: sound length (optional) lx: extended sound length (Option)  
233(e9h) Channel 2 SWEEP Settings  
e9 sd st sd:sweep depth st:sweap time  
234(eah) Channel 3 Noise Setting  
ea no no: noise mode  
235(ebh) Waveform Switching  
eb wv wv:waveform number  
236(ech) Volume Envelop Switch  
ec am am: Volume Envelop Number  
237(edh) Sound Envelop Switch  
ed pc pc: Sound Envelop Number  
238(eeh) Loop  
ee lc lc: loop count  
239(efh) Loop end  
	ef  
240(f0h) Loops are passed through the last loop  
	f0  
241(f1h) Forced key off  
	f1  
242(f2h)-253(fdh) Reservation  
254(feh) Checkpoint  
	fe  
255(ffh) Truck End  
	ff

<a id="hcat-doc-history-txt"></a>

### hcat/doc/history.txt

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Humming Cat Sound Driver for WonderWitch  /  history.txt  
English reference translation  /  WWGP 2002-73

Sound Driver 'Humming Cat' for WonderWitch  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Copyright (C) 2002  DOI Hiroyuki  
Change log

•Format  
Release No. Date  
Program-name Version  
· Contents

\* If nothing is written in the content field, it is not changed.

•History  
β01				2002/02/10  
	hcatIL		0.01  
· First release.

β02				2002/03/05  
· Other works in the item of "Handling · Disclaimer" of readme.txt  
Adding the handling when embedded.  
	hcatIL		0.02  
· Volume command, corresponding to the detune command.  
· Fix some bugs when playing multiple tracks.  
	hcmml		0.01  
· First version. Only compile score data.  
(No waveform, no envelop)  
	libbcat  
· HummingCat Support, Memory Management, console backdrop  
The function group of temporary release.

β03				2002/03/10  
	hcatIL		0.03  
· Change the scaling setting when the built-in speaker output.  
(You may be able to specify it by the user in the future)  
· Corresponsible for closures.  
· Supports tempo command · default length command.  
	hcmml		0.02  
· Fixed a bug that the affix did not work when the sound length is omitted.  
· Corresponsible for closures.  
· Supports tempo command · default length command.  
· Fix memory release forget to mid-half.  
	libbcat

β04				2002/05/12  
· Change the format of the resource pack. ( Groonga--\>0.02)  
Recompile from MML files because there is no compatibility.  
· Added DMC version to 8.26--\> 8.27.  
	hcatIL		0.04  
· Remove push/pop before and after BIOS call (other than ax).  
· Waveform switch, Implement volume/sound level envelop switch.  
· Sound length ratio / relative volume / pan pot (absolute / relative) / relative detune /  
Implement pitch shift (absolute/relative).  
· Implement master volume change function.  
· New function\_hcat\_set\_driver\_mode.  
· Supports Ch3 noise mode.  
· Supports loop commands.  
· After the performance, fix the bug that you forgot to rewind the score state.  
· After set score data, perform start request before interruption  
Fix bugs that were not played properly when they were put out.  
· Implement pronuncising permission/banning mode.  
	hcmml		0.03  
· When processing the default length command, inside the compiler  
Fixed a bug that had forgotten to change the default sound length.  
· The upper case/lowercase should not be distinguished,  
Fixed a bug that only uppercase accepted.  
· Supports weight/pitch shift.  
· Supports formatting changes in resource packs.  
hcmmlj 0.04 (Starting from 0.04)  
· Rewrite the same level as hcmml 0.03 with Java.  
· Change the description method of command line.  
-In/-Fn/-En/-Sn  
· Corres to the definition of waveform/volume envelop/volume Envelop.  
· Relative volume / pan pot (absolute / relative) / relative detune /  
Supports relative pitch shift.  
· Pack comments supported.  
· Waveform switch, corresponding to volume/sound level envelop switch.  
· Supports noise mode switch.  
· Supports loop commands. (but not nested level)  
· Multiple score description, corresponding to score comments.  
	hcplay		0.01  
· First release.  
	libbcat

<a id="hcat-doc-function-txt"></a>

### hcat/doc/function.txt

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Humming Cat Sound Driver for WonderWitch  /  function.txt  
English reference translation  /  WWGP 2002-73

• Function Commentary  
\_\_hcat\_calc\_workarea\_size Calibrate work area size  
\_\_hcat\_init Initialize drivers  
\_\_hcat\_release Free Driver  
\_\_hcat\_chain\_hook Chain/Unlock interrupt hucks (unmounted)  
\_\_hcat\_get\_workarea Get the address of the work area  
\_\_hcat\_set\_waveform Set waveform data  
\_\_hcat\_set\_ampenv Set the volume envelop  
\_\_hcat\_set\_pchenv Set the sound level envelop  
\_\_hcat\_assign\_track Assign tracks to slots  
\_\_hcat\_set\_score Set score data  
\_\_hcat\_check\_status Check the status of the performance  
\_\_hcat\_play Play from the top  
\_\_hcat\_continue Resume Performance  
\_\_hcat\_stop Stop playing  
\_\_hcat\_enable\_output Pronuncising (34)  
\_\_hcat\_change\_speed Change the speed of the performance  
\_\_hcat\_change\_mastervol Change Master Volume  
\_\_hcat\_start\_cs Start a conduct sequence (unimplemented)  
\_\_hcat\_stop\_cs Stop the conduct sequence (unimplemented)  
\_\_hcat\_set\_driver\_mode Setting Driver Operating Mode

\_\_hcat\_calc\_workarea\_size { Specify the size of the work area }  
Input: \[BP+ 6\](w) = number of slots to be secure  
\[BP+ 8\](w)=Number of tracks to be secure  
Output: AX=Work area size  
Operation: Slots · From Tracks, Work Area Size  
Calculator  
\_\_hcat\_init can be used before calling.  
(it doesn’t mean it)

\_\_hcat\_init { initialize the driver }  
Input: \[BP+ 6\](d)=far pointer to intvector\_t type structure  
\[BP+10\](d)=far pointer to the top of the work area (0:0 is secure from IRAM)  
\[BP+14\](w)=Number of slots to be secure  
\[BP+16\](w)=Number of tracks to be secure  
\[BP+18\](w)=Interrupted Frequency  
\[BP+20\](w)=SRAM bank number of user process  
Output: AX=Ejector code(0:Success, Negative:Failure)  
Operation: Initialize the work area used by the driver.  
The work area is paragraph boundary (16 bytes)  
must be aligned.  
If the address of the work area is not specified,  
Automatically secures from IRAM. (Not tested)  
Specify the total number of tracks to be used in all slots.  
Connection to interrupt hucks is on the user process side  
\_\_hcat\_init is intvector\_t type structure  
set the data you need, so it is  
Please register with Hock.

\_\_hcat\_n { free driver }  
Input: None  
Output: AX=Ejector code(0:Success, Negative:Failure)  
Operation: Free Driver.  
Before calling this function, unsubscribe the interrupt foot  
Please do it.

\_\_hcat\_chain\_n { chain/uncheck interrupt fock }  
Input: \[BP+ 6\](d)=far pointer to intvector\_t type structure  
Output: AX=Ejector code(0:Success, Negative:Failure)  
Operation: Chains the specified routine behind the driver.  
Whenever interrupted, the routine after the driver is processed  
Called.  
Passing the NULL pointer, unchained.

\_\_hcat\_get\_workarea { get the address of the work area }  
Input: None  
Output: DX: AX = Head address of work area (far pointer)  
(Nur (0000:0000) is returned when error occurs.  
Operation: The first address of the work area that the driver uses  
Get.  
In principle, writing is prohibited for work area.  
If the work area is rewritten during the driver operation,  
What's happening is not known.

\_\_hcat\_set\_waveform { Set Waveform data }  
Input: \[BP+ 6\](w)=Corrugated Data Number  
\[BP+ 8\](d)=far pointer to waveform data  
Output: AX=Ejector code(0:Success, Negative:Failure)  
Operation: Set waveform data.

\_\_hcat\_set\_ampenv { Set volume envelop }  
Input: \[BP+ 6\](w)=Volume Envelop Number  
\[BP+ 8\](d)=far pointer to volume envelop  
Output: AX=Ejector code(0:Success, Negative:Failure)  
Operation: Set the volume envelop.

\_\_hcat\_set\_pchenv { Set the sampling envelop }  
Input: \[BP+ 6\](w) = ontei enberee  
\[BP+ 8\](d)=far pointer to the pitch envelop  
Output: AX=Ejector code(0:Success, Negative:Failure)  
Operation: Set the pitch envelop.

\_\_hcat\_assign\_track { assign track to slots }  
Input: \[BP+ 6\](w)=Slot number  
\[BP+ 8\](w) = number of tracks assigned  
Output: AX=Ejector code(0:Success, Negative:Failure)  
Action: Assign the number specified in the slot.  
before set score data with \_\_hcat\_set\_score  
You must assign a track.  
Once assigned slots, unless you release the driver  
You can not re-assign.

\_\_hcat\_set\_score { Set score data }  
Input: \[BP+ 6\](w)=Slot number  
\[BP+ 8\](d) = Far pointer to score data  
\[BP+12\](w)=Priority  
\[BP+14\](w)=Instant mode (0: Dataset only, 1: Immediated performance)  
Output: AX=Ejector code(0:Success, Negative:Failure)  
Work: Set score data.  
When you specify 1 in the instant mode, start playing immediately. (Untested)

\_\_hcat\_check\_status { Check the status of the performance }  
Input: \[BP+ 6\](w)=Slot number  
Output: AX=0:During stop, 1:Discosed request,  
2: The request for playing, 3: playing, Negative: error  
Action: Check the slot status of the specified number, return.

\_\_hcat\_play { Play from the beginning }  
Input: \[BP+ 6\](w)=Slot number  
: \[BP+ 8\](w) = Pronuncting mode (0: Prohibition, 1: Permission)  
Output: AX=Ejector code(0:Success, Negative:Failure)  
Action: Start playing score data from the beginning.  
The performance begins at the time of the next interrupt.  
Normally, 1 is specified in the pronuncising mode. If 0 is specified,  
The performance process is not actually pronounced.

\_\_hcat\_cospere { resume playing }  
Input: \[BP+ 6\](w)=Slot number  
: \[BP+ 8\](w) = Pronuncting mode (0: Prohibition, 1: Permission)  
Output: AX=Ejector code(0:Success, Negative:Failure)  
Work: Resume playing score data from the previous stop position.  
The performance begins at the time of the next interrupt.  
If you have not yet played yet, you can still play until the score ends  
If the performance is finished, play from the beginning.  
If you are playing now, continue playing as it is.  
Normally, 1 is specified in the pronuncising mode. If 0 is specified,  
The performance process is not actually pronounced.

\_\_hcat\_stop { stop playing }  
Input: \[BP+ 6\](w)=Slot number  
Output: AX=Ejector code(0:Success, Negative:Failure)  
Works: Stop playing scores.  
If you are actually playing, it is the next interrupt is entered.

\_\_hcat\_enable\_output { pronuncunciation value }  
Input: \[BP+ 6\](w)=Slot number  
\[BP+ 8\](w)=Track number(bit0:Track 0,...)  
Output: AX=Ejector code(0:Success, Negative:Failure)  
Operation: Allows the pronuncising of the specified slot/track.  
However, whether the actual pronuncising is determined according to the priority  
. If there is a slot that accounts for higher priority, then  
will be pronounced.  
If there is a slot that is playing before the same priority, then  
Pronuncising allowed slots will be preferred. Previously playing  
Slots are automatically prohibition. (Performance processing itself)  
Follow Us

\_\_hcat\_change\_speed { Change the speed of the performance }  
Input: \[BP+ 6\](w)=Slot number  
\[BP+ 8\](w)=Speed(Standard)  
Output: AX=Ejector code(0:Success, Negative:Failure)  
Action: Change the playing speed of the specified slot.

\_\_hcat\_change\_mastervol { Change Master Volume }  
Input: \[BP+ 6\](w)=Slot number  
\[BP+ 8\](w)=Track number(bit0:Track 0,...)  
\[BP+10\](w)=Master Volume  
Output: AX=Ejector code(0:Success, Negative:Failure)  
Action: Change the master volume of the specified slot.  
You can specify each track.

\_\_hcat\_start\_n { Start a conduct sequence }  
Input: \[BP+ 6\](d) = far pointer to the conduct sequence data  
Output: AX=Ejector code(0:Success, Negative:Failure)  
Operation: Starts a conduct sequence.

\_\_hcat\_stop\_n { Stop the conduct sequence }  
Input: None  
Output: AX=Ejector code(0:Success, Negative:Failure)  
Operation: Stops the conduct sequence.

\_\_hcat\_set\_driver\_mode { Setting the driver's operating mode }  
Input: \[BP+ 6\](w)=function number  
\[BP+ 8\](w)=Parameter  
Output: AX=Ejector code(0:Success, Negative:Failure)  
Function: Set the operation mode of the sound driver.  
The following features are currently implemented.  
Function Number 0: Built-in speaker output scaling setting  
(Parameter = 0)

---

[← WWGP catalogue](../README.md)
