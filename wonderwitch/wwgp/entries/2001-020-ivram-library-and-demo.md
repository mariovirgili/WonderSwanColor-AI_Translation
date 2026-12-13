# IVRAM Library and Demo

**WonderWitch Grand Prix 2001, entry No. 20**

die (Daisuke Sawada)

> A video memory library with a working demonstration and separate source material.

*Open · 1 FX · 2 FR*

## Download from Qute (original archive)

- [iv101gp.zip](http://wwgp.qute.co.jp/2001/entry/00020/iv101gp.zip) — Original package · 58.2 KiB
- [ivdemo.fx](http://wwgp.qute.co.jp/2001/entry/00020/ivdemo.fx) — FX · 17.8 KiB
- [src101.zip](http://wwgp.qute.co.jp/2001/entry/00020/src101.zip) — Original package · 48.1 KiB

### Individual WonderWitch files (2)

A single FX file may need other resources. The original package keeps the files together.

- [src101/icon.fr](http://wwgp.qute.co.jp/2001/entry/00020/src101/icon.fr) — Resource · 272 B
- [src101/ivdemob.fr](http://wwgp.qute.co.jp/2001/entry/00020/src101/ivdemob.fr) — Resource · 6.3 KiB

### More from Qute (1)

- [README.txt](http://wwgp.qute.co.jp/2001/entry/00020/README.txt) — Original document · 1.1 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| iv101gp.zip | `e7ce463369b866dc00fad7fdbeb733385b96c609de6f129e76568e0553603b34` |
| ivdemo.fx | `f0725d7d7e3424d549b288e27a9001c84abdc9b669d81798cd6d7f3338ababb2` |
| src101.zip | `2b319e3419dcd9c1baf73dac1f1d9c832e8cf92aa1d22303b569cc06a1f2d7b3` |
| icon.fr | `fb724df5be925472f6fc91028f3370e5fbc8242c5ca8f6046b906615c5abcf54` |
| ivdemob.fr | `2f2325ce3bc4b1bd965f87c65482f5148b6b78bfeb1b5607003125c2b6c5ae9c` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part A](http://wwgp.qute.co.jp/2001/entry2001a.zip)

## English reading copies

- [README.txt](#readme-txt)
- [ivram.html](#ivram-html)

<a id="readme-txt"></a>

### README.txt

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00020/README.txt) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

IVRAM Library and Demo  /  README.txt  
English reference translation  /  WWGP 2001-20

IVRAM Demo (c) 2000 die(die@zonze.nu, Daisuke Sawada)

· Title

IVRAM Library and Demo

· About the author

die (Daisuke Sawada)  
&nbsp;&nbsp;email: die@zonze.nu

· How to use

How to run a demo  
Transfer ivd.fx to /rom0 and run 'IVRAM demo'. \[ivdemo.fx\]

· System requirements

The operating environment confirmed is WonderSwan, OS1.0.0.

· Concepts

IVRAM is a software sprite drawing with WonderWitch.  
This is a library to make it possible. Detailed explanation is available on the following pages.  
Please refer to the following.

&nbsp;http://nu.zonze.nu/ww/ivram.html

\* I also attached ivram.html when applying.

· About the source

Demo, which is attached to the IVRAM source.  
Makefile is for my environment only, so please edit it.

IVRAM library writes in most x86. A coagulation suspicion command  
I don't use it, but I'm using most of the assemblies such as MASM, TASM, etc.  
I think that you can assemble.  
(If you don't modify it, you can also use.obj)

· History

00/08/08 1.00 Unpublished  
00/08/18 1.01 \*.obj attachment, minor correction, self-precedented malloloc use

01/17 16 1.01gp Application for making memories (^ ^; · No change.

<a id="ivram-html"></a>

### ivram.html

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

IVRAM library for WW  
Kiwa Mono Library "IVRAM"  
(c) 2000 die(die@zonze.nu)  
Origin of an affair  
oh, oh, a great fun walderWitch!!!  
When reading WitchTech ML, c.mos is a shy word of “(not using BIOS)” directly drawn to IRAM. Is the character definition table visible as a hyo? I guessed, but I thought that I could not use the access speed of IRAM.  
IRAM is faster than SRAM. So, if you put the character data here, set it in bulk with font\_set\_colordata(), it will be a suspicious VRAM. When you read the source, the standard jpn2 starts with 0E00h, asc1 and 2E00h. I thought that I could use 2000h if I use "asc1" and pull the SP 2000h. 2000h (1919) If said, all characters are required to define the memory size (512\*16=8192). "  
I thought I tried to do a lot of things, but I don't do it well. The behavior changes, and even the entire definition of the BIOS call is quite slow in the first place. But the first guess from this strange behavior was revived. "Is it sure that the character table is visible?" Try not to call font\_set\_colordata() to try. The screen will change! Of course the speed is also a step.  
IRAM is filled from the edge and it is only possible (laughs). But I can't fill all of the screen with more complex configuration I thought. So remembered that two screens that are not on the manual called in the startup routine. xxx\_set\_vram() is a name. I know what is doing, at least it seems to be different by the type of startup routine. So, I found that the default jpn2 is a very simple mapping. s s t s o s r s u s  
Important information (or not, all with this)  
jpn2 Startup routine is used to set SCREEN2 only simple screen mode, 0:0x2000((BYTE far\*)0x00002000L) I think the character definition memory is mapped from. Each character is the same as the format used in font\_set\_colordata().  
If you use screen\_set\_char() to clean the character for 28x18 minutes, the memory address of the character unit is (y\*28+x)\*16+0x2000 (x\*18+y) \*16+0x2000) is required by a simple expression. 0x200 is not necessary to segment 0x2000.  
This information is useful regardless of the IVRAM library. It is possible to use screen BIOS etc. to make a little effect or to make a vector drawing faster.  
Note: While preparing a variety of to announce this library, this information itself is being announced first. Therefore it is not to be proud of (^ ^;.  
RAM  
I wrote the above information in the IVRAM library. Unfortunately, it is a very recommended alternative to people.  
· Screen BIOS and text BIOS are not available except for some (not available if not known).  
· sprite, screen overlap, scrolling and said hardware functions are not available. (It may be useful if you do your best. )  
If you are looking for something to use, you can do it.  
· I ignore the limits such as 512 characters and 128 sprites, the sprite feature by fully-software (but the character-unit coordinates).  
I’m sure that some people’s eyes were shining (laughs). A, I write for the sake of the case, it is not fast, or it is slow (crying). If you still have interest (or ), download the following files and try to run the demo. X Cross,A,B operation, START finish. It is recommended to push each key because the key sense is spicy (so delicious).  
iv101.zip (Demonstration, with IVRAM source, about 54KB)  
I have only 4 frames (laughter) for a second, so I have told you that it is "slow" in advance, but still it is quite a demo (^ ^). This demo is to update all frames to know the performance of IVRAM. The result is 4 frames with the background effect, and the result is that the hardware sprite shows a large number of characters that are absolutely impossible.  
The proud mode is finished (laughs), "Oho, if this is the game you want to see," it is not a totally unnecessary alternative. I will be self-satisfactory.  
Renderer  
This function is called sprite for convenience, but it realizes sprite by the mechanism called "rendaler" in the actual IVRAM. IVRAM is the basic of all characters, but the coordinates and display units are also the characters, and the drawing of each character is done by renderer. For example, ivs\_add\_sprite() is a function that registers the character as sprite in its frame, but the renderer function for sprite is also registered inside the IVRAM.  
It is a mechanism that is not very meaningful, if you want to do special drawing, write a special renderer, you can register it. Of course, you can add the same rules as the usual sprite (and you have registered later). In the demo, we have registered sample renderer for background effects. Although the background tile looks like the character change, in fact, the pattern is only one type, and it is doing bit calculation by renderer from it.  
In this section, you can use the "registration" button, but if you are called ivs\_add\_sprite(), you can register sprite (rendaler) information and you will not draw it. When you call ivs\_end\_render() at the end of each frame processing, call all registered renderers to perform the drawing process. Since the overlapping etc. is transferred to the character definition memory from going on the buffer, the thiratsuki should be quite prevented.  
Virtual VRAM  
IVRAM must prepare virtual VRAM for rendering process at once with ivs\_end\_render(). Virtual VRAM is a buffer of "Maximum weight per character\*28\*18\*sizeof(WORD)". By default, the number of layers is 4 (IVS\_OVER: 2\_), so it is possible to add up to 4 pieces. If you specify it more than that, you can remove the second renderer from the bottom and draw the upper one. Even four will not be a problem. (You can also increase your order)  
Virtual VRAM is an array of characters, and indexes are aligned to the registered sprite information. 0xFFFF is the end flag, so if less than 4 pieces, put 0xFF at the end. If you have 0xFFFFFF at the beginning, it means that you do not draw the character. You don’t need to have a ending flag when all four are registered.  
Character  
As a usual tool for software sprite, drawing is done in a way called "AND operation with mask pattern, OR operation with character pattern". If you try to realize this using bmpcnv.exe as it is, it will be that while creating a mask pattern when drawing. So, you can use the function to create character data for IVRAM from the read 'BM' data. But this is also a problem. The data creation destination is only SRAM, so it will result in a data segment. (Although IVRAM is a library to eat memory)  
So we’ve been step further, and we’ve made it possible to handle dedicated character data as a resource. This can be used to define different segments depending on the mmap(). This resource is called 'IV' resource. To make the 'IV' resource, you have to attach a tool called bm2iv.exe. This tool is just to convert 'BM' resource file to 'IV' resource file.  
This idea has a future. If the 'IV' resource is separated from mask pattern and drawing pattern, the drawing pattern should be used in all four colors. But to deal with this, you must be able to output the 'IV' resource directly at the stage of bmpcnv. bmpcnv seems to have already announced the derivative version, but I wonder.  
For IVRAM, you can register up to four characters by default. You can also register the main and background characters separately (^ ^)  
From now on  
I think that there is a room to tune even the author himself because I made it with a feeling that I must be able to move. But I'm going to add a little more features before that. At least what does the text display do?  
Acknowledgments  
BAN, Qute, c.mos, greek.  
WW page registration

---

[← WWGP catalogue](../README.md)
