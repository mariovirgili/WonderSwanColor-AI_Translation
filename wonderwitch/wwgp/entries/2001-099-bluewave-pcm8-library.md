# BlueWave PCM8 Library

**WonderWitch Grand Prix 2001, entry No. 99**

AOI☆

> A PCM audio library for the WonderWitch edition of LSI-C.

*Open · 1 FX*

## Download from Qute (original archive)

- [bwpcm8.lzh](http://wwgp.qute.co.jp/2001/entry/00099/bwpcm8.lzh) — Original package · 298.9 KiB

### Individual WonderWitch files (1)

A single FX file may need other resources. The original package keeps the files together.

- [bwpcm8/pcm8demo.fx](http://wwgp.qute.co.jp/2001/entry/00099/bwpcm8/pcm8demo.fx) — FX · 334.4 KiB

### More from Qute (1)

- [bwpcm8/README.txt](http://wwgp.qute.co.jp/2001/entry/00099/bwpcm8/README.txt) — Original document · 9.4 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| bwpcm8.lzh | `f359e4059634f428fa30236f409fc02cfd58fe86f5493deca5d99145fde5ca62` |
| pcm8demo.fx | `6c835fa4641c5d22327e04b5e11ed7060816fa5b234c8ea8f8ed165d771af6af` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part B](http://wwgp.qute.co.jp/2001/entry2001b.zip)

## English reading copies

- [bwpcm8/README.txt](#bwpcm8-readme-txt)

<a id="bwpcm8-readme-txt"></a>

### bwpcm8/README.txt

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00099/bwpcm8/README.txt) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

BlueWave PCM8 Library  /  README.txt  
English reference translation  /  WWGP 2001-99

┌─────────────────────────────────┐  
│ BlueWave PCM8 library ver. : Windows (WWGP 2001 version) nn ▲  
│     for WonderSwan with WonderWitch                      (^^)     (geta)  
│   Copyright(C)2001 AOI☆(aoi@i.am)                    (x  )o  ▼  
└─────────────────────────────────┘

\-----------------------------------------------------------------------------  
\#1 · Introduction  
\-----------------------------------------------------------------------------

This software is PCM library for WonderWitch LSI-C (bwpcm8.lib).  
Provides the following features:

· Up to 8 sound synthesizers  
· Supports 4bit ADPCM format (X68k format) suitable for long-term playback (choose with 8-to-sound composition)  
· Sampling rate selection (12kHz, 6kHz, 4kHz, 3kHz)  
· PCM data playback of 64KB or more  
· Loop playback, loop count function equipped

The library is composed of the following files:  
README.txt ... Documentation  
bwpcm8.lib ... Library  
bwpcm8.h ... header file  
bwcnv.exe ... BWPCM8 Resource Converter  
pcm8demo.fx ... Demo program  
&nbsp;&nbsp;source/  
pcm8demo.c ... Demo program source  
pcm8demo.cf ... sampling file  
makefile ... makefile of pcm8d, 4.fx (for LSI-C) \[pcm8demo.fx\]  
bwcnv.c ... source of bwcnv.exe (for LSI-C)  
Other sources are not available at this time.

\* About Demo Program  
A button, PCM synthetic playback test (12kHz, MAX5 sound synthesizer)  
B button, ADPCM long-term playback test (at 6kHz, 293, 584byte, about 1 minute and 30 seconds)

\*Limitations  
In this version, it is unfortunately up to 5 sounds that can be played without processing drop in 12 kHz.  
6kHz or less can play up to 8 sounds without any processing degradation. (It is very heavy)

The demo program in this version uses free audio data.  
The LIB itself is the target for evaluation. The demo program is for evaluation of the operation until the end.  
Please refer to the prototype sample.

\-----------------------------------------------------------------------------  
\#2 · System requirements  
\-----------------------------------------------------------------------------  
Supported hardware :  WonderSwan  ,  WonderSwan Color  
Version: WonderWitch 1.1.0  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;FreyaOS     1.1.0  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;FreyaBIOS   1.0.0  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;c/w Meg     1.1.0  
: LPT-86 for WonderWitch  
Operating environment : MS Windows98 DOS windows

\-----------------------------------------------------------------------------  
\#3 · How to use the library  
\-----------------------------------------------------------------------------  
(1) Supported Format  
bwpcm8.lib can handle the following format of audio data.

· PCM data in resource file created by sndcnv  
8bit Mono PCM, max 64KB (by limitation of sndcnv)

· PCM data in resource file created by bwcnv  
8bit Mono PCM, 1MB max (restricted to memory size)  
4bit Mono APCM, 1MB max (restricted to memory size)

· PCM data on memory  
8bit Mono PCM or 4bit Mono APCM

(2)How to use  
Include “bwpcm8.h” in source file.  
Specify "bwpcm8.lib" as a link file.  
sound driver (sound.il) is not used when running.

(3)Important notes  
Because static LANK is used, functions using static LANk interrupt, and  
il(sound.il etc.) is not available at the same time.

(4) Functions provided

◆Start using PCM driver (PCM8\_OPEN)  
C calling syntax  
&nbsp;&nbsp;&nbsp;&nbsp;void near pcm8\_open( int pcm\_id, int freq\_id );  
Arguments:  
pcm\_id: 0= 8bit Mono PCM mode  
1= 4bit Mono APCM Mode  
freq\_id: PCM\_FREQ\_12K= : : 912kHz  
PCM\_FREQ\_6K = sampling 6kHz  
PCM\_FREQ\_4K = sampling 4kHz  
PCM\_FREQ\_3K = sampling 3kHz  
Return value:  
(None)  
Function details:  
Configurable LANK Timer / PCM Driver as Count End interrupt handler  
Register  
Up to 8 sounds can be synthesized in 8bit Mono PCM mode.  
4bit Mono APCM mode is only single sound, but it can be played for a long time.  
Notes:  
As the current version of the actual power, it can be played without degradation at 12kHz.  
madedesu  .

◆Closed PCM driver (PCM8\_ )  
C calling syntax  
&nbsp;&nbsp;&nbsp;&nbsp;void near pcm8\_close(int last\_intcall\_interval);  
Arguments:  
last\_intcall\_interval: 0= 'LANK timer interrupt' is prohibited  
1 or more = preset counter value  
Return value:  
(None)  
Function details:  
Revert the interrupt handler of the Count End of the sampling LANK timer.  
last\_intcall\_interval at  0 wo shiteisu ruto  ,  ikou no HBLANK taimaa warikomi  
ban (DISABLE). Set this value to 1 or higher and preset counter value  
Set the static preset mode.

◆Regeneration of PCM resources (PCM8\_START)  
C calling syntax  
&nbsp;&nbsp;&nbsp;&nbsp;int near pcm8\_start(int channel, int id, int flag);  
Arguments:  
channel: 0= Use an empty channel  
1~8= Play PCM using Channel 1 (~ )  
id: Resource id  
flag: 0= Normal Playback  
FLG\_LOOP= Loop playback  
Return value:  
Channel number (1~0. 0 if error  
Function details:  
Play PCM data in resource file.  
When PCM playback is successful, the channel number used as the return value is returned.

sndcnv and bwcnv format are automatically judged.  
In 4bit Mono APCM mode, channel is always ignored and channel 1  
shiyoushi masu  .  
8bit Mono PCM mode, if 0 is specified on channel, empty  
Use the nel. If you prefer a free channel, you can play any loop  
Stop channels and use that channel. All chants  
When the nel was loop playback, it ends without anything, and returns 0 return value.

◆Play PCM on memory (PCM8\_START\_MEM)  
C calling syntax  
&nbsp;&nbsp;&nbsp;&nbsp;int near pcm8\_start\_mem(int channel, int flag, BYTE far \*dat, DWORD size);  
Arguments:  
channel: 0= Use an empty channel  
1~8= Play PCM using Channel 1 (~ )  
flag: 0= Normal Playback  
FLG\_LOOP= Loop playback  
dat: First address of data (far pointer)  
size: Data length (32bit)  
Return value:  
Channel number (1~0. 0 if error  
Function details:  
Play PCM data on memory.  
When PCM playback is successful, the channel number used as the return value is returned.

sndcnv and bwcnv format are automatically judged.  
In 4bit Mono APCM mode, channel is always ignored and channel 1  
shiyoushi masu  .  
8bit Mono PCM mode, if 0 is specified on channel, empty  
Use the nel. If you prefer a free channel, you can play any loop  
Stop channels and use that channel. All chants  
When the nel was loop playback, it ends without anything, and returns 0 return value.

◆ PCM playback waiting (PCM8\_WAIT)  
C calling syntax  
&nbsp;&nbsp;&nbsp;&nbsp;void near pcm8\_wait(int channel);  
Arguments:  
channel: 1~8= Channel number  
Return value:  
(None)  
Function details:  
Wait until the PCM playback of the specified channel is finished.  
In the channel that is playing loop, unplay loop.

◆PCM playback stop (PCM8\_STOP)  
C calling syntax  
&nbsp;&nbsp;&nbsp;&nbsp;void near pcm8\_stop(int channel);  
Arguments:  
channel: 1~8= Channel number  
Return value:  
(None)  
Function details:  
Stop PCM playback on the specified channel.

◆Channel status lead (PCM8\_READ\_STATUS)  
C calling syntax  
&nbsp;&nbsp;&nbsp;&nbsp;unsigned near pcm8\_read\_status(int channel);  
Arguments:  
channel: 1~8= Channel number  
Return value:  
Status: The following logical.  
FLG\_P: PCM playback  
FLG\_LOOP= Loop  
FLG\_NEXT= Renewables available (not supported)  
Function details:  
Returns the status of the specified channel.

◆Number of loops of specified channels (PCM8\_READ\_LOOP\_COUNT)  
C calling syntax  
&nbsp;&nbsp;&nbsp;&nbsp;unsigned near pcm8\_read\_loop\_count(int channel);  
Arguments:  
channel: 1~8= Channel number  
Return value:  
Loops  
Function details:  
Returns the number of loops when the specified channel is playing loop.  
65536 times return to 0.

\-----------------------------------------------------------------------------  
\#4 · How to make resource file  
\-----------------------------------------------------------------------------

bwcnv to handle 8bit mono WAV files with bwpcm8.lib  
Convert. Because there is no sampling frequency conversion function, it is necessary to  
Please prepare the WAV file of the frequency.

Run command line of DOS as follows.

&nbsp;&nbsp;bwcnv \[\<optines\>\] \<source filename\> \[\<destination filename\>\]

\<source filename\> contains the original WAV file name,  
\<degation filename\> is the name of the resource file.  
The resource file name is omitted. If omitted, it will be WAV file name.fr.

Options are as follows:

-f\<format\>: Specify format. -f1 8bit PCM, -f2 4bit ADPCM.  
-f1 is optional.  
-d\<id\> : Specify the resource ID. If omitted, it is -d0.

\-----------------------------------------------------------------------------  
\#5 · Exemption from responsibility  
\-----------------------------------------------------------------------------

This software is free, free, and free.  
Please note that we are not responsible for the results of operation.  
(I will write it as a promise:-)

\-----------------------------------------------------------------------------  
\#6 · Author information, Other  
\-----------------------------------------------------------------------------  
Author : AOI\*  
cds.ne.jp \[aoi@cds.ne.jp\]  
Website : http://www.vector.co.jp/authors/VA004239/

\#The name of the product in this package, the company name is the trademark and registered trademark of each company.

2001/ 1/31 written by AOI\*  
\[EOF\]

---

[← WWGP catalogue](../README.md)
