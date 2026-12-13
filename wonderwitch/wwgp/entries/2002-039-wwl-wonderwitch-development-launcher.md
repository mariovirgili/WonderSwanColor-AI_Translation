# WWL — WonderWitch Development Launcher

**WonderWitch Grand Prix 2002, entry No. 39**

Kazuhisa Kobayashi · Development tool

> Launch WonderWitch development tools from one desktop application.

*Tools*

## Download from Qute (original archive)

- [wwlnew.LZH](http://wwgp.qute.co.jp/2002/entry/00039/wwlnew.LZH) — Original package · 184.2 KiB

### More from Qute (1)

- [wwl/readme.html](http://wwgp.qute.co.jp/2002/entry/00039/wwl/readme.html) — Original document · 6.9 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| wwlnew.LZH | `11e8b03dc787577eec15cf452d0a272755b6c0fd0f379ed488db7279538bbdc8` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2002/allworks.htm)
- [Collection ZIP · 2002 · Tools](http://wwgp.qute.co.jp/2002/entry/wwgp2002_tool_entry.zip)

## English reading copies

- [wwl/readme.html](#wwl-readme-html)
- [wwl/wwl07new/Tools/MMage033/doc/README.htm](#wwl-wwl07new-tools-mmage033-doc-readme-htm)
- [wwl/wwl07new/Tools/wwput/wwPut.txt](#wwl-wwl07new-tools-wwput-wwput-txt)
- [wwl/wwl07new/Tools/MMage033/COPYING.txt](#wwl-wwl07new-tools-mmage033-copying-txt)

<a id="wwl-readme-html"></a>

### wwl/readme.html

[Original on Qute](http://wwgp.qute.co.jp/2002/entry/00039/wwl/readme.html) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Title  
WWL — WonderWitch Development Launcher  
Genre  
Development tool  
Author : Hitoshi NAKABA  
kassan@po4.lcv.ne.jp  
Website http://www.bi.wakwak.com/~kassan/prog  
Other information \*  
How to use: See below  
Operating environment Windows98 (recognized)  
Operating model (WonderSwan, PC)  
OS version Windows98 etc.  
Other information \*  
Concept  
Highlights  
Compact, Message Window Standalone, Any Tool Can Be Registered  
Easy to use with accessories  
Technical notes \*  
"WonderWitch Launcher(WWL)"  
WonderWitch is a new kind of techno? command line base. Manuals are also described in the method, but it is not good to work efficiency. While many people try to improve these environments are made of integrated development, because the simplest thing is slight as possible, I make and use simple runch type things myself.  
Editor, compiler, falconvert, emulator, continuous work with transfer to real machine, or can be performed alone. The following applications are assigned to the button in the initial state.  
Editor Notepad Changeable to any editor  
Compiler  
File Conversion WWitch LSIC  
Fixed with mkfent.exe current radar with WWitch  
Mir-Mage  
(by Tomoyuki 'ZRY' )  
It is possible to re-send.  
Real-time transfer · Run wwPut  
(GAE/N.Ikeno) Fixed in current sampling  
It is possible to re-send.  
◆ Installation  
Download WWL(ver0.7)(213KB)  
\* Please decompress to C:\\WWitch.  
WonderWitch will install the folder as follows.  
Download and unzip the compressed file above in this C:\\WWitch folder, and then, the tool group used for program development  
Create a "Tools" folder to store, and expand it as follows.  
Also, create the folder "Myprog" for the development program source.  
C:\\  
├ WWitch Installation folder  
├- bin Tools, Commands  
├- bin16 16bit edition Tool, Command  
├- include file  
├- lib library, startup routine  
├─ lsic86ww LSI C-86 for WonderWitch  
├- fbin backup OS binary  
├- il extension indirect library  
├- doc online manual, documentation  
Sample Program  
├- src tool source program  
├- contrib  
\|  
├- Tools  
\| \|  
├- wwl WonderWitch Launcher  
exe launcher \[wwl.exe\]  
\_ wwl.ini WWL configuration file  
\|  
├- MMage033 Emulator Mir.Mage folder  
├- wwput to real machine · Folder for execution wwput  
├- bmpcnv2 BMPCNV folder for easy program to run on Win  
├- sndcnv2 folder for simple program to run the included SNDCNV on Win  
└- Myprog Development Program Source folder  
\|  
hello sample program hello  
\* To display 2byte characters in the emulator "Mir  
Erisa fonts are required separately. For more information, please see Mir.Mage documentation.  
◆ How to use  
When you execute "wwl.exe" created in the wwl folder, the screen like left will start.  
Select from the list box when using a project already exists (program source),  
When creating a new file, enter "E-number: 8 characters or less" in the text box.  
Click OK button.  
The project does not create a special configuration file,  
Simply create a folder in the "Myprog" folder of its name.  
This is the file of the necessary image files and header files.  
If the project is specified, the launcher will appear in the title bar (project name).  
Button is "Editor" "compile · convert" "emulator" "transfer to real machine · execute" from left side  
can be executed. If no errors are made in compilation, the emulator or transfer is executed continuously,  
Messages are sent to the message window.  
Menu  
File menu  
1) New project Set new project.  
2) Open a project Open an already existing project  
3) Edit the transfer settings file to set the transfer time to the actual machine. Open the file with the registered editor.  
4) Exit WWL.  
The ap location that started from the launcher does not end.  
"Settings" menu  
1) Button startup file Set the application to assign to each button.  
Editor, you can set up from 1 to 3 users.  
Set the character to display in the button.  
Parameters cannot be added in this version. (Only startup)  
2)Coordination executing Sets the behavior to do after compilation.  
3) Display Sets the message window and other display.  
Launch the tool that comes with WonderWitch in the "Attachment Tool" menu.  
Each tool is to work on Windows, and is to be a simple app.  
1) Fal format converter No settings in current version  
2) Bitmap converting tool Call BMPCNV.  
3) Call SNDCNV to perform data conversion tool. (Only Wave file in current zip code)  
4) Start TransMagic.  
5) Open DOS console DOS window.  
Help Menu  
1)WW manual c:\\WWitch\\doc will open the manual in your browser.  
◆ Other information  
Wonder Wicth Launcher is free software.

<a id="wwl-wwl07new-tools-mmage033-doc-readme-htm"></a>

### wwl/wwl07new/Tools/MMage033/doc/README.htm

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

WonderMage - WonderWitch emulator on Win32 -  
MiracleMage - WonderWitch emulator on Win32 -  
version 0.33 Readme.htm  
Last update 4/18/2001  
System requirements  
DirectX is set up and is expected to work with Win32 environment (Windows95/98/NT/2000). Developed in Windows 2000, Windows98/NT (SP)  
The operation in the environment is confirmed. DirectX is ok if it is 5.0 or higher, but it may work even in previous versions. However, screen mode is  
16-bit Color Please try it more (not working in 256 colors, sintered).  
2bytes You need Erisa font to display characters (see sections of how to use for more information).  
Also, the binary release from version0.33 is compiled with MingW, and to run  
MSVCRT.DLL is required (MSVCRT. DLL if OS version is Windows 98 or later)  
should be installed as standard). If MSVCRT.DLL is not available, download from here.  
How to use  
MiracleMage runs WonderWitch operating environment on Windows-based OS  
This is an emulator for reprogramming on PC. To use it, first of all, WonderWitch  
You need an application (.fx file) that works above. Also, you need to have a Erisan font to show 2bytes characters. The way to set up a font is:  
Download Original Version of Erisa Font (elisa100.lzh) from Erisa font website  
Unfold the downloaded file, and then EL-S100.FNT file in it  
Copy to the same folder as MMage.exe  
at OK.  
First, run MMage.exe. The title screen will appear.  
Select Open from File menu here, or choose WonderWitch application you want to work, or drag and drop files to this window. After the file is read, the following window appears, so WonderWitch  
If you want to specify an argument to the application, enter here. Press OK or return key if you don’t need it (you can also pass this step by setting).  
After the input is finished, the execution will start immediately. For example, the WonderWitch  
Select SAM&PLE (WWitch\\contrib\\games\\xmas\_lcc.fx) to display the following screen.  
WonderWitch key input is done by the PC keyboard. WonderWitch keys and  
The PC key is as follows.  
WonderWitch Key  
Supported PC Key  
KEY\_UP1  
On the cursor key  
KEY\_RIGHT1  
Right cursor key  
KEY\_DOWN1  
Under Cursor Key  
KEY\_LEFT1  
Cursor key left  
KEY\_UP2  
'I' key  
KEY\_RIGHT2  
'L' key  
KEY\_DOWN2  
'K' key  
KEY\_LEFT2  
'J' key  
KEY\_A  
Space or 'Z' key  
KEY\_B  
'X' key  
KEY\_START  
TAB Key  
For example, if you press the TAB key on the title screen of SAM&PLE,  
This screen will allow you to move the character with the cursor key and jump it with the space key.  
Emulation of File System  
The micleMage version0.20 emulation of the file system is implemented. WonderWitch  
/rom0 and /ram0 are "current directory \\rom0", "current directory\\ram0"  
Map to. The directory mapped can be set to arbitrary. WonderWitch  
Files in the application are placed in these directories.  
This is done as a file operation.  
File system emulation is not complete yet, testing is not enough. mmap()  
is not implemented.  
The file name of MiracleMage is used as is the file name of Windows. WonderWitch  
filename is 16bytes, so the filename is the beginning of the Windows filename.  
16bytes is a file name recognized by MiracleMage.  
The mapped Windows file does not need to include the header of the WonderWitch transfer format (.fx) file (mkfent  
(and not). Also, even if the mkfent file is present, the header 128bytes will not be considered as header. In future releases, fx  
The file with the extension is expected to be a specification that is considered to be with the header.  
MiracleMage  
You can configure MiracleMage from the file menu settings. Configuration information is in the current directory.  
saved in a file called mmage.ini.  
Other information  
MiracleMage is freeware. It does not guarantee any warranty. The author is not responsible for any damages caused by this software.  
GNU General Public License is a license. You can re-publish or modify the license.  
See COPYING.  
For information about MiracleMage, please see the following page.  
http://www04.u-page.so-net.ne.jp/td5/zry/WonderWitch/  
Also, to aim for a better tool, opinions from users, requests, behavior/bug report, I would like you to send us.  
Copyright 2001 Tomoyuki 'ZRY' Nakano.  
feedback:zry@td5.so-net.ne.jp

<a id="wwl-wwl07new-tools-wwput-wwput-txt"></a>

### wwl/wwl07new/Tools/wwput/wwPut.txt

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

WWL — WonderWitch Development Launcher  /  wwPut.txt  
English reference translation  /  WWGP 2002-39

WonderWitch File Transfer Tool  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"wwPut"  
&nbsp;&nbsp;GAE/N.Ikeno 2000-2001

■ wwPut

WonderWitch comes with a file transfer application called TransMagic, but it is a slender that launched Ichiichi to send files, I think many people want to transfer with command line. I created wwPut. Also, there is also a function to run automatically after transfer.

• How to use

\>wwputw \[-x\] \[Reporter...\] \[/Reporter\]

-x Run after transfer.  
-d Run de-frag before transfer.  
In WonderWitch filesystem, the area is that even if you delete the file  
Because it is not recycled, you should do it sometimes de-fraged.  
De-Fragg time takes a lot of time to transfer files.  
-r Delete files.  
-# Debug mode. Tap the log.  
Source Specify the source file name.  
Specify the destination. Always start from /.

The string starting with '/' will be determined as the destination. The two below will be the same result.

&nbsp;&nbsp;wwputw c:\\a.txt /rom0  
&nbsp;&nbsp;wwputw /rom0 c:\\a.txt

Also, when running  
-d option if the Ctrl key has been pressed  
-x option if the static key is pressed  
is added.

• Port and speed setting

No port and speed settings. TransMagic settings are read and used from the registry, please set them in TransMagic beforehand.

If you want to use wwPut in an environment not installed TransMagic, double-click on the included transmagic\_registory.reg. The information required for the registry is saved. If you want to change the COM port, edit the contents of transmagic\_registory.reg with the text editor and install it, or rewrite the registry that corresponds to the registry editor.

• Convenient usage

command line The person who is a command line should copy it to the path.

If you like a mouse, make a shortcut to the "SendTo" directory, it might be useful because you can transfer files from anywhere on the command line to WonderWitch at any time.

Also, when related to the file extension.fx, please note that the file cannot be transferred correctly if the file is not enclosed with double quotation. (e.g.\>"c:\\windows\\wputw.exe" "%1") \[wwputw.exe\]

• Error handling

I have a pretty good addition error handling. Even if you fail it may not be error.

• Transfer of files with automatic conversion

The file name after the transfer is the file name managed by OS (Windows). If the actual file is "ABC.txt", ""\>wwPut abc.txt", the file name after the transfer is "AFC.txt". (This sentence is considered to be the case-sensitive difference). In FreyaOS, you should be aware of the application that handles files because the file name is case-sensitive.

• Resource value when auto-converting

If the file extension is not.fr in ML, the -1 is set to be reasonable, so such processing is expected.

• Reprinting / Re-Distribution

wwPut package is reprintable. wwPut package is a set of (1) wwputw.exe, (2) wwPUT.txt. You can compress with lha or zip, or distribute it with your created application.  
If you are recording in books, please contact us.

• Author contact

Please contact ww@nikeno.net for any questions or comments.

&nbsp;&nbsp;http://nikeno.net/

• History

0.00  00/07/15  
· Create  
0.01  00/07/16  
· Add -x option  
0.02  00/07/18  
· De-de-de-fraged after file removal  
· Change the file name registered in the OS of the file name when converting and transferring  
· Change the mode setting from RWM to RW with default conversion.  
0.03  00/07/18  
· Fixed de-frag was not working well  
· Supports transferring multiple files  
- When the static key is pressed at startup, the -x option is executed.  
· When Ctrl is pressed when startup, the -d option is executed.  
0.04  00/08/03  
· Resolved problems that do not work on PC-98x1 system (laughs by Mr. Hironori)  
0.05  ??/??/??  
· Change timeout value because timeout is easy to come (?)  
0.06  01/04/25  
· Change the resource value setting method when converting files  
· Don't make the window active when it starts  
· Fixed a problem that focus will be undefined at the end (Win2k)  
0.07  01/05/23  
· Make de-faffining run before transferring  
· If the cause of the transfer error is insufficient, de-fan is executed (probably)  
· Allows the -r option to delete files  
· -# Publish options

<a id="wwl-wwl07new-tools-mmage033-copying-txt"></a>

### wwl/wwl07new/Tools/MMage033/COPYING.txt

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

WWL — WonderWitch Development Launcher  /  COPYING.txt  
English reference translation  /  WWGP 2002-39

GNU GENERAL PUBLIC LICENSE  
		       Version 2, June 1991

&nbsp;Copyright (C) 1989, 1991 Free Software Foundation, Inc.  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;59 Temple Place, Suite 330, Boston, MA  02111-1307  USA  
&nbsp;Everyone is permitted to copy and distribute verbatim copies  
&nbsp;of this license document, but changing it is not allowed.

			    Preamble

&nbsp;&nbsp;The licenses for most software are designed to take away your  
freedom to share and change it.  By contrast, the GNU General Public  
License is intended to guarantee your freedom to share and change free  
software--to make sure the software is free for all its users.  This  
General Public License applies to most of the Free Software  
Foundation's software and to any other program whose authors commit to  
using it.  (Some other Free Software Foundation software is covered by  
the GNU Library General Public License instead.)  You can apply it to  
your programs, too.

&nbsp;&nbsp;When we speak of free software, we are referring to freedom, not  
price.  Our General Public Licenses are designed to make sure that you  
have the freedom to distribute copies of free software (and charge for  
this service if you wish), that you receive source code or can get it  
if you want it, that you can change the software or use pieces of it  
in new free programs; and that you know you can do these things.

&nbsp;&nbsp;To protect your rights, we need to make restrictions that forbid  
anyone to deny you these rights or to ask you to surrender the rights.  
These restrictions translate to certain responsibilities for you if you  
distribute copies of the software, or if you modify it.

&nbsp;&nbsp;For example, if you distribute copies of such a program, whether  
gratis or for a fee, you must give the recipients all the rights that  
you have.  You must make sure that they, too, receive or can get the  
source code.  And you must show them these terms so they know their  
rights.

&nbsp;&nbsp;We protect your rights with two steps: (1) copyright the software, and  
(2) offer you this license which gives you legal permission to copy,  
distribute and/or modify the software.

&nbsp;&nbsp;Also, for each author's protection and ours, we want to make certain  
that everyone understands that there is no warranty for this free  
software.  If the software is modified by someone else and passed on, we  
want its recipients to know that what they have is not the original, so  
that any problems introduced by others will not reflect on the original  
authors' reputations.

&nbsp;&nbsp;Finally, any free program is threatened constantly by software  
patents.  We wish to avoid the danger that redistributors of a free  
program will individually obtain patent licenses, in effect making the  
program proprietary.  To prevent this, we have made it clear that any  
patent must be licensed for everyone's free use or not licensed at all.

&nbsp;&nbsp;The precise terms and conditions for copying, distribution and  
modification follow.

		    GNU GENERAL PUBLIC LICENSE  
&nbsp;&nbsp;&nbsp;TERMS AND CONDITIONS FOR COPYING, DISTRIBUTION AND MODIFICATION

&nbsp;&nbsp;0. This License applies to any program or other work which contains  
a notice placed by the copyright holder saying it may be distributed  
under the terms of this General Public License.  The "Program", below,  
refers to any such program or work, and a "work based on the Program"  
means either the Program or any derivative work under copyright law:  
that is to say, a work containing the Program or a portion of it,  
either verbatim or with modifications and/or translated into another  
language.  (Hereinafter, translation is included without limitation in  
the term "modification".)  Each licensee is addressed as "you".

Activities other than copying, distribution and modification are not  
covered by this License; they are outside its scope.  The act of  
running the Program is not restricted, and the output from the Program  
is covered only if its contents constitute a work based on the  
Program (independent of having been made by running the Program).  
Whether that is true depends on what the Program does.

&nbsp;&nbsp;1. You may copy and distribute verbatim copies of the Program's  
source code as you receive it, in any medium, provided that you  
conspicuously and appropriately publish on each copy an appropriate  
copyright notice and disclaimer of warranty; keep intact all the  
notices that refer to this License and to the absence of any warranty;  
and give any other recipients of the Program a copy of this License  
along with the Program.

You may charge a fee for the physical act of transferring a copy, and  
you may at your option offer warranty protection in exchange for a fee.

&nbsp;&nbsp;2. You may modify your copy or copies of the Program or any portion  
of it, thus forming a work based on the Program, and copy and  
distribute such modifications or work under the terms of Section 1  
above, provided that you also meet all of these conditions:

&nbsp;&nbsp;&nbsp;&nbsp;a) You must cause the modified files to carry prominent notices  
&nbsp;&nbsp;&nbsp;&nbsp;stating that you changed the files and the date of any change.

&nbsp;&nbsp;&nbsp;&nbsp;b) You must cause any work that you distribute or publish, that in  
&nbsp;&nbsp;&nbsp;&nbsp;whole or in part contains or is derived from the Program or any  
&nbsp;&nbsp;&nbsp;&nbsp;part thereof, to be licensed as a whole at no charge to all third  
&nbsp;&nbsp;&nbsp;&nbsp;parties under the terms of this License.

&nbsp;&nbsp;&nbsp;&nbsp;c) If the modified program normally reads commands interactively  
&nbsp;&nbsp;&nbsp;&nbsp;when run, you must cause it, when started running for such  
&nbsp;&nbsp;&nbsp;&nbsp;interactive use in the most ordinary way, to print or display an  
&nbsp;&nbsp;&nbsp;&nbsp;announcement including an appropriate copyright notice and a  
&nbsp;&nbsp;&nbsp;&nbsp;notice that there is no warranty (or else, saying that you provide  
&nbsp;&nbsp;&nbsp;&nbsp;a warranty) and that users may redistribute the program under  
&nbsp;&nbsp;&nbsp;&nbsp;these conditions, and telling the user how to view a copy of this  
&nbsp;&nbsp;&nbsp;&nbsp;License.  (Exception: if the Program itself is interactive but  
&nbsp;&nbsp;&nbsp;&nbsp;does not normally print such an announcement, your work based on  
&nbsp;&nbsp;&nbsp;&nbsp;the Program is not required to print an announcement.)

These requirements apply to the modified work as a whole.  If  
identifiable sections of that work are not derived from the Program,  
and can be reasonably considered independent and separate works in  
themselves, then this License, and its terms, do not apply to those  
sections when you distribute them as separate works.  But when you  
distribute the same sections as part of a whole which is a work based  
on the Program, the distribution of the whole must be on the terms of  
this License, whose permissions for other licensees extend to the  
entire whole, and thus to each and every part regardless of who wrote it.

Thus, it is not the intent of this section to claim rights or contest  
your rights to work written entirely by you; rather, the intent is to  
exercise the right to control the distribution of derivative or  
collective works based on the Program.

In addition, mere aggregation of another work not based on the Program  
with the Program (or with a work based on the Program) on a volume of  
a storage or distribution medium does not bring the other work under  
the scope of this License.

&nbsp;&nbsp;3. You may copy and distribute the Program (or a work based on it,  
under Section 2) in object code or executable form under the terms of  
Sections 1 and 2 above provided that you also do one of the following:

&nbsp;&nbsp;&nbsp;&nbsp;a) Accompany it with the complete corresponding machine-readable  
&nbsp;&nbsp;&nbsp;&nbsp;source code, which must be distributed under the terms of Sections  
&nbsp;&nbsp;&nbsp;&nbsp;1 and 2 above on a medium customarily used for software interchange; or,

&nbsp;&nbsp;&nbsp;&nbsp;b) Accompany it with a written offer, valid for at least three  
&nbsp;&nbsp;&nbsp;&nbsp;years, to give any third party, for a charge no more than your  
&nbsp;&nbsp;&nbsp;&nbsp;cost of physically performing source distribution, a complete  
&nbsp;&nbsp;&nbsp;&nbsp;machine-readable copy of the corresponding source code, to be  
&nbsp;&nbsp;&nbsp;&nbsp;distributed under the terms of Sections 1 and 2 above on a medium  
&nbsp;&nbsp;&nbsp;&nbsp;customarily used for software interchange; or,

&nbsp;&nbsp;&nbsp;&nbsp;c) Accompany it with the information you received as to the offer  
&nbsp;&nbsp;&nbsp;&nbsp;to distribute corresponding source code.  (This alternative is  
&nbsp;&nbsp;&nbsp;&nbsp;allowed only for noncommercial distribution and only if you  
&nbsp;&nbsp;&nbsp;&nbsp;received the program in object code or executable form with such  
&nbsp;&nbsp;&nbsp;&nbsp;an offer, in accord with Subsection b above.)

The source code for a work means the preferred form of the work for  
making modifications to it.  For an executable work, complete source  
code means all the source code for all modules it contains, plus any  
associated interface definition files, plus the scripts used to  
control compilation and installation of the executable.  However, as a  
special exception, the source code distributed need not include  
anything that is normally distributed (in either source or binary  
form) with the major components (compiler, kernel, and so on) of the  
operating system on which the executable runs, unless that component  
itself accompanies the executable.

If distribution of executable or object code is made by offering  
access to copy from a designated place, then offering equivalent  
access to copy the source code from the same place counts as  
distribution of the source code, even though third parties are not  
compelled to copy the source along with the object code.

&nbsp;&nbsp;4. You may not copy, modify, sublicense, or distribute the Program  
except as expressly provided under this License.  Any attempt  
otherwise to copy, modify, sublicense or distribute the Program is  
void, and will automatically terminate your rights under this License.  
However, parties who have received copies, or rights, from you under  
this License will not have their licenses terminated so long as such  
parties remain in full compliance.

&nbsp;&nbsp;5. You are not required to accept this License, since you have not  
signed it.  However, nothing else grants you permission to modify or  
distribute the Program or its derivative works.  These actions are  
prohibited by law if you do not accept this License.  Therefore, by  
modifying or distributing the Program (or any work based on the  
Program), you indicate your acceptance of this License to do so, and  
all its terms and conditions for copying, distributing or modifying  
the Program or works based on it.

&nbsp;&nbsp;6. Each time you redistribute the Program (or any work based on the  
Program), the recipient automatically receives a license from the  
original licensor to copy, distribute or modify the Program subject to  
these terms and conditions.  You may not impose any further  
restrictions on the recipients' exercise of the rights granted herein.  
You are not responsible for enforcing compliance by third parties to  
this License.

&nbsp;&nbsp;7. If, as a consequence of a court judgment or allegation of patent  
infringement or for any other reason (not limited to patent issues),  
conditions are imposed on you (whether by court order, agreement or  
otherwise) that contradict the conditions of this License, they do not  
excuse you from the conditions of this License.  If you cannot  
distribute so as to satisfy simultaneously your obligations under this  
License and any other pertinent obligations, then as a consequence you  
may not distribute the Program at all.  For example, if a patent  
license would not permit royalty-free redistribution of the Program by  
all those who receive copies directly or indirectly through you, then  
the only way you could satisfy both it and this License would be to  
refrain entirely from distribution of the Program.

If any portion of this section is held invalid or unenforceable under  
any particular circumstance, the balance of the section is intended to  
apply and the section as a whole is intended to apply in other  
circumstances.

It is not the purpose of this section to induce you to infringe any  
patents or other property right claims or to contest validity of any  
such claims; this section has the sole purpose of protecting the  
integrity of the free software distribution system, which is  
implemented by public license practices.  Many people have made  
generous contributions to the wide range of software distributed  
through that system in reliance on consistent application of that  
system; it is up to the author/donor to decide if he or she is willing  
to distribute software through any other system and a licensee cannot  
impose that choice.

This section is intended to make thoroughly clear what is believed to  
be a consequence of the rest of this License.

&nbsp;&nbsp;8. If the distribution and/or use of the Program is restricted in  
certain countries either by patents or by copyrighted interfaces, the  
original copyright holder who places the Program under this License  
may add an explicit geographical distribution limitation excluding  
those countries, so that distribution is permitted only in or among  
countries not thus excluded.  In such case, this License incorporates  
the limitation as if written in the body of this License.

&nbsp;&nbsp;9. The Free Software Foundation may publish revised and/or new versions  
of the General Public License from time to time.  Such new versions will  
be similar in spirit to the present version, but may differ in detail to  
address new problems or concerns.

Each version is given a distinguishing version number.  If the Program  
specifies a version number of this License which applies to it and "any  
later version", you have the option of following the terms and conditions  
either of that version or of any later version published by the Free  
Software Foundation.  If the Program does not specify a version number of  
this License, you may choose any version ever published by the Free Software  
Foundation.

&nbsp;&nbsp;10. If you wish to incorporate parts of the Program into other free  
programs whose distribution conditions are different, write to the author  
to ask for permission.  For software which is copyrighted by the Free  
Software Foundation, write to the Free Software Foundation; we sometimes  
make exceptions for this.  Our decision will be guided by the two goals  
of preserving the free status of all derivatives of our free software and  
of promoting the sharing and reuse of software generally.

			    NO WARRANTY

&nbsp;&nbsp;11. BECAUSE THE PROGRAM IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY  
FOR THE PROGRAM, TO THE EXTENT PERMITTED BY APPLICABLE LAW.  EXCEPT WHEN  
OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES  
PROVIDE THE PROGRAM "AS IS" WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED  
OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF  
MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE.  THE ENTIRE RISK AS  
TO THE QUALITY AND PERFORMANCE OF THE PROGRAM IS WITH YOU.  SHOULD THE  
PROGRAM PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING,  
REPAIR OR CORRECTION.

&nbsp;&nbsp;12. IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING  
WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR  
REDISTRIBUTE THE PROGRAM AS PERMITTED ABOVE, BE LIABLE TO YOU FOR DAMAGES,  
INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL OR CONSEQUENTIAL DAMAGES ARISING  
OUT OF THE USE OR INABILITY TO USE THE PROGRAM (INCLUDING BUT NOT LIMITED  
TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY  
YOU OR THIRD PARTIES OR A FAILURE OF THE PROGRAM TO OPERATE WITH ANY OTHER  
PROGRAMS), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE  
POSSIBILITY OF SUCH DAMAGES.

		     END OF TERMS AND CONDITIONS

	    How to Apply These Terms to Your New Programs

&nbsp;&nbsp;If you develop a new program, and you want it to be of the greatest  
possible use to the public, the best way to achieve this is to make it  
free software which everyone can redistribute and change under these terms.

&nbsp;&nbsp;To do so, attach the following notices to the program.  It is safest  
to attach them to the start of each source file to most effectively  
convey the exclusion of warranty; and each file should have at least  
the "copyright" line and a pointer to where the full notice is found.

&nbsp;&nbsp;&nbsp;&nbsp;\<one line to give the program's name and a brief idea of what it does.\>  
&nbsp;&nbsp;&nbsp;&nbsp;Copyright (C) \<year\>  \<name of author\>

&nbsp;&nbsp;&nbsp;&nbsp;This program is free software; you can redistribute it and/or modify  
&nbsp;&nbsp;&nbsp;&nbsp;it under the terms of the GNU General Public License as published by  
&nbsp;&nbsp;&nbsp;&nbsp;the Free Software Foundation; either version 2 of the License, or  
&nbsp;&nbsp;&nbsp;&nbsp;(at your option) any later version.

&nbsp;&nbsp;&nbsp;&nbsp;This program is distributed in the hope that it will be useful,  
&nbsp;&nbsp;&nbsp;&nbsp;but WITHOUT ANY WARRANTY; without even the implied warranty of  
&nbsp;&nbsp;&nbsp;&nbsp;MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the  
&nbsp;&nbsp;&nbsp;&nbsp;GNU General Public License for more details.

&nbsp;&nbsp;&nbsp;&nbsp;You should have received a copy of the GNU General Public License  
&nbsp;&nbsp;&nbsp;&nbsp;along with this program; if not, write to the Free Software  
&nbsp;&nbsp;&nbsp;&nbsp;Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA  02111-1307  USA

Also add information on how to contact you by electronic and paper mail.

If the program is interactive, make it output a short notice like this  
when it starts in an interactive mode:

&nbsp;&nbsp;&nbsp;&nbsp;Gnomovision version 69, Copyright (C) year  name of author  
&nbsp;&nbsp;&nbsp;&nbsp;Gnomovision comes with ABSOLUTELY NO WARRANTY; for details type \`show w'.  
&nbsp;&nbsp;&nbsp;&nbsp;This is free software, and you are welcome to redistribute it  
&nbsp;&nbsp;&nbsp;&nbsp;under certain conditions; type \`show c' for details.

The hypothetical commands \`show w' and \`show c' should show the appropriate  
parts of the General Public License.  Of course, the commands you use may  
be called something other than \`show w' and \`show c'; they could even be  
mouse-clicks or menu items--whatever suits your program.

You should also get your employer (if you work as a programmer) or your  
school, if any, to sign a "copyright disclaimer" for the program, if  
necessary.  Here is a sample; alter the names:

&nbsp;&nbsp;Yoyodyne, Inc., hereby disclaims all copyright interest in the program  
&nbsp;&nbsp;\`Gnomovision' (which makes passes at compilers) written by James Hacker.

&nbsp;&nbsp;\<signature of Ty Coon\>, 1 April 1989  
&nbsp;&nbsp;Ty Coon, President of Vice

This General Public License does not permit incorporating your program into  
proprietary programs.  If your program is a subroutine library, you may  
consider it more useful to permit linking proprietary applications with the  
library.  If this is what you want to do, use the GNU Library General  
Public License instead of this License.

---

[← WWGP catalogue](../README.md)
