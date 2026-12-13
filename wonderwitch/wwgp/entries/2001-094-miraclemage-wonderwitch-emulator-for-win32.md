# MiracleMage (WonderWitch Emulator for Win32)

**WonderWitch Grand Prix 2001, entry No. 94**

Tomoyuki Nakano

> A Windows emulator project for WonderWitch development.

*Open*

## Download from Qute (original archive)

- [MiracleMage.zip](http://wwgp.qute.co.jp/2001/entry/00094/MiracleMage.zip) — Original package · 84.4 KiB

### More from Qute (1)

- [MiracleMage/README.htm](http://wwgp.qute.co.jp/2001/entry/00094/MiracleMage/README.htm) — Original document · 7.0 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| MiracleMage.zip | `eca6fa3c67f7d8d707c7c52df24f75e1854f7fade2963cf1c511c3880f392ee5` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part B](http://wwgp.qute.co.jp/2001/entry2001b.zip)

## English reading copies

- [MiracleMage/README.htm](#miraclemage-readme-htm)

<a id="miraclemage-readme-htm"></a>

### MiracleMage/README.htm

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00094/MiracleMage/README.htm) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

WonderMage - WonderWitch emulator on Win32 -  
MiracleMage - WonderWitch emulator on Win32 -  
Readme.htm  
Last update 1/31/2001  
Title  
MiracleMage. It was originally planned to be named WonderMage, but it was abbreviated  
I just named it here because it turns 180 degrees of WonderWitch(WW).  
About the author  
Tomoyuki Nakano  
zry@td5.so-net.ne.jp  
http://www04.u-page.so-net.ne.jp/td5/zry/  
How to use  
MiracleMage runs WonderWitch operating environment on Windows-based OS  
This is an emulator for reprogramming on PC. To use it, first of all, WonderWitch  
You need an application (.fx file) that works above.  
First, run MMage.exe. The title screen will appear.  
Select Open from File menu here, and select WonderWitch application you want to work. In the File Open dialog  
OPress K to reads and runs immediately. For example, WonderWitch  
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
System requirements  
DirectX is set up and is expected to work with Win32 environment (Windows95/98/NT/2000). Developed in Windows 2000, Windows98/NT (SP)  
The operation in the environment is confirmed. I think that DirectX is ok if it is 5.0 or higher, but it may work even in previous versions.  
Concept  
"Comfortable WonderWitch development environment!"  
If you are a person who has developed WonderWitch, you should want to do some debug environment. Transfer→verification→debug repeating requires quite a neglect. If you are a little application, you might be a little more familiar, but if you are a bit more complex application, you will be a little bit more spontaneous. This is not interesting.  
MiracleMage reduces the burden of these developers and WonderWitch  
I don’t expect that WonderWitch world will be much more exciting by continuing the great application.  
Highlights  
I’m not sure what is the appeal, but it’s still not complete.  
I am very impatient to publish unfinished things, but I have been affected by the contest.  
In the present situation, many features of WonderWitch are not supported, and there are few compatibility. The application that works is rarer. Also, it is slow even if it works. SAM&PLE  
I hope that MiracleMage will be looking forward to the future.  
In the future, we will continue to tune up while incorporating the following functions.  
Color Corres  
Vertical Screen Mode  
External interrupt  
IL Support  
Sound (if possible)  
After these are realized, I will enhance the function for debug, but it is a stage that I am considering how to make it.  
Technical notes  
MiracleMage is a MM virtual hardware, WonderWitch BIOS emulation, CPU  
This is a part of the emulation. This is a piece of cake by Mr. Sakai about WonderWitch BIOS emulation.  
WonX  
to work in Win32 environment, and also CPU emulation  
David Hedley’s policy is using some of the pcemu modifications (thanks to the authors of these amazing software).  
MM Virtual Hardware is a part that realizes virtual hardware for working WonderWitch applications. sampling, emulator control, memory management, keyboard and input/output to screen, CPU  
The software interrupt to WonderWitch BIOS emulation routine, the occurrence of external interrupts (not implemented), FreyaOS  
MM Virtual Hardware  
WonderSwan + WonderWitch is unrelated to hardware configuration, and does not emulate at hardware level. All  
BIOS level emulation.  
It is not that the current state is a beautiful module. WonX  
If you attach a compatible library like 8086 CPU emulator, you might be able to emulator?  
The result is this, which is not yet a genius of trial production. I think that it is redesigned because it has a mead of realization.  
Other information  
MiracleMage is freeware. It also has no warranty. The license is  
GNU General Public License  
MiracleMage information and updates are available on the following pages.  
http://www04.u-page.so-net.ne.jp/td5/zry/WonderWitch/  
Copyright 2001 Tomoyuki 'ZRY' Nakano.  
feedback:zry@td5.so-net.ne.jp

---

[← WWGP catalogue](../README.md)
