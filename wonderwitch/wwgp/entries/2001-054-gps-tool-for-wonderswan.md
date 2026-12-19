# GPS TOOL for WonderSwan

**WonderWitch Grand Prix 2001, entry No. 54**

Hiroaki Nakamura

> Record GPS data on the move and transfer it back to a PC for management.

*Open · 1 FX*



## English patch

![GPS TOOL for WonderSwan, English patch](img/GPS-TOOL-for-WonderSwan-World-Ja-WonderWitch-Unl.png)

- [GPS TOOL for WonderSwan (WonderWitch) (EN v0.9).bps](../../patches/GPS%20TOOL%20for%20WonderSwan%20(WonderWitch)%20(EN%20v0.9).bps) for the No-Intro dump `GPS TOOL for WonderSwan (World) (Ja) (WonderWitch) (Unl).wsc`

How to apply it, what is translated and the known issues: [WonderWitch patches](../../patches/README.md).

## Download from Qute (original archive)

- [gar2ws.ZIP](http://wwgp.qute.co.jp/2001/entry/00054/gar2ws.ZIP) — Original package · 46.5 KiB

### Individual WonderWitch files (1)

A single FX file may need other resources. The original package keeps the files together.

- [gar2ws/bin/gar2ws.fx](http://wwgp.qute.co.jp/2001/entry/00054/gar2ws/bin/gar2ws.fx) — FX · 13.0 KiB

### More from Qute (1)

- [gar2ws/doc/README.htm](http://wwgp.qute.co.jp/2001/entry/00054/gar2ws/doc/README.htm) — Original document · 7.8 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| gar2ws.ZIP | `4a33a39482316000cebe16e098af0a4f9ed59d3b6e71bb10dafd9a437cd01f22` |
| gar2ws.fx | `08d3e0d9070db0ce4e77b975aed35234ba757b66138eec6c9fa82b68dad284ff` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part A](http://wwgp.qute.co.jp/2001/entry2001a.zip)

## English reading copies

- [gar2ws/doc/README.htm](#gar2ws-doc-readme-htm)

<a id="gar2ws-doc-readme-htm"></a>

### gar2ws/doc/README.htm

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00054/gar2ws/doc/README.htm) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

README  
Title  
GPS TOOL for WonderSwan  
About the author  
NAKAMURA Hiroaki  
nak@pluto.dti.ne.jp  
http://www.pluto.dti.ne.jp/~nak/  
Concept  
"WonderSwan is brought to outdoor sports and it is external memory of Handy GPS"  
Handy GPS is a GPS of the size of the cell phone used mainly in outdoor sports.  
One of its features, there is a track (Track) that records your travel journey to the internal memory of the GPS body.  
By transferring tracks (= track log) recorded during outdoor activities to your computer after home, data can be used and accumulated.  
GARMIN’s Handy GPS is a simple, simple, PC interface software,  
You can interact with your PC with memory data inside GPS by your own binary communication protocol.  
There is one problem here.  
There is a limit in the internal memory of the handy GPS.  
If you are acting on a bike, the track log will be full with roughly half a day (1000 points in the number of tracks).  
Even if you are traveling for a week, you can only record the amount of the day.  
\*This is a model that owns GPS12. There is also a model that has a large capacity external memory · · · · is expensive.  
The full track log is not able to record any new tracks if you do not download it from the GPS body.  
To download the internal memory contents from GPS, I need a PC or PDA installed in serial port.  
The heavy and delicate battery is poorly battery laptop is unsuitable for outdoors.  
PDAs such as Palm are also good, but the main body and development tools are too expensive.  
That point, WonderSwan is for this purpose.  
· The body is cheap. You can drop in the mountain road or destroy the river.  
· Because the development environment (WonderWitch) is cheap and serial control is possible, you can make the necessary S/W yourself.  
· No shortage in the Flash-curry capacity of the dedicated cartridge.  
· Battery has excellent. And it is only 3 if you cut it, you can buy it.  
The track log downloaded to WonderSwan will be saved as a log file in the Flash  
And after you go home, upload data from WonderSwan to PC to manage it.  
In other words, I aim to use WonderSwan as a handy GPS external memory.  
How to use  
GPS TOOL for WonderSwan  
Track Receiver  
Connect GPS and WonderSwan, download track log from GPS to WonderSwan.  
Track Send  
Connect WonderSwan to PC and upload track log from WonderSwan.  
Config  
Set the number of reception timeouts, BEEP sound ON/OFF etc.  
The configuration contents are saved as /ram0/garmin.ini file.  
GPS Connection Test  
To check if there is no problem with the cable connection with GPS, mode to test the serial transmission and reception.  
Displays the model ID and firmware version of GPS when the communication is successful.  
Track log flow when using GPS TOOL for WonderSwan  
First, go to the outdoor with Garmin GPS and WonderSwan.  
Start track logging to the radar and MTB tooling.  
Once the GPS internal memory track log is full after a few hours, download the track log from GPS to WonderSwan.  
Set the GPS interface format as "GARMIN"  
Connect WonderSwan and GPS with a communication cable (swan cable + GPS connection cable)  
"Track reception" on WonderSwan side S/W (GPS TOOL for WonderSwan)  
→Save the received data as a log file to /ram0, and the file name is in the format "TRK000.LOG".  
Clear GPS internal memory to resume track log  
And then home.  
Upload the track log saved in WonderSwan to PC.  
Connect WonderSwan to PC with a communication cable (swan cable + cross cable)  
Select the log file to upload with the S/W (GPS TOOL for WonderSwan) on WonderSwan side and execute "Track transmission"  
Run track download from PC interface software  
(If you try to download from GPS)  
→WonderSwan emulates GARMIN GPS communication protocol, so the PC-side interface software is  
recognize that GPS is connected, sucking track log that is stored in log file  
\* What is an interface software? It works on Windows with S/W to connect GARMIN GPS and PC.  
There are many convenient and high-performance freewareware.  
WonderSwan and GPS connection  
GARMIN’s handy GPS is eTrex. This model is a two-unit battery.  
Work, the size is also 2/3 of WonderSwan (photo below).  
eTrex  
The serial output of the GPS side is RS232C level, so the connection with WonderSwan is for electric level conversion.  
Include a swan cable (WonderWitch accessory) or a substantial functional product.  
· Audio connector \<---\> Dsub-9 male  
The GPS side must have a communication cable.  
GARMIN’s genuine cables are available, but share hard connectors are distributed.  
We can also make cheap self-made by people who are doing it.  
· GPS dedicated plug \<--\> Dsub-9 female  
When connecting GPS→WonderSwan  
WonderSwan: polarized connector \<---\> Dsub-9 male: Dsub-9 female \<---\> GPS dedicated plug : GPS  
WonderSwan→PC  
WonderSwan: polarized connector \<---\> Dsub-9 male: Dsub-9 female \<---\>Dsub-9 female: PC  
\* Same as when the WonderWitch is transferred  
System requirements  
The following conditions are useful for those who satisfy all.  
GARMIN’s handy GPS (GPS12,eTrex, etc.) which can be used for GARMIN's proprietary binary output  
Owns a communication cable to connect GPS and PC (Windows)  
In the environment where you can connect to WonderSwan and PC  
Installed GPS interface software on PC  
\*Kashmir 3D(ver.6.22)  
or check the operation with GarAtlas(ver.1.24)  
Supported hardware  
WonderSwan  
WonderSwan Color  
OS version  
FreyaOS Ver.1.1.0  
Technical notes  
Interface with GPS  
ANA (National Marine Electronics Association)  
There is a communication standard.  
Of course, GARMIN GPS can be output at EA-0183, but EA is 4800bps communication standard.  
WonderSwan  
In other words, GPS only supports EA does not directly connect with WonderSwan.  
However, GARMIN’s unique communication specifications  
GARMIN Communication Protocol Interface Specification  
If you want to communicate with WondewSwan, you can use the following link:  
(In addition to binary communication, there is also a model that can output the position information of the text format in 1 second interval)  
\*GARMIN GPS outputs RS232C level  
WonderSwan and S-Series receiver unit IPS series with unique text format output  
Contact Us  
\* IPS: 2CMOS/TTL level output  
If you have a GPS interface, you can easily navigate in real-time with WonderSwan.  
sentou ni modoru

---

[← WWGP catalogue](../README.md)
