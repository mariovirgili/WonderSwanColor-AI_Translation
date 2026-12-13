# Portable Line Monitor

**WonderWitch Grand Prix 2001, entry No. 76**

Katsuhisa Takahashi

> A project combining external hardware, firmware and a WonderSwan monitoring application.

*Open · 1 FX · 1 FR*

## Download from Qute (original archive)

- [LineMon.zip](http://wwgp.qute.co.jp/2001/entry/00076/LineMon.zip) — Original package · 157.2 KiB

### Individual WonderWitch files (2)

A single FX file may need other resources. The original package keeps the files together.

- [LineMon/rsmon\_bin/RSMon.fx](http://wwgp.qute.co.jp/2001/entry/00076/LineMon/rsmon_bin/RSMon.fx) — FX · 11.7 KiB
- [LineMon/rsmon\_src/rsmonicon.fr](http://wwgp.qute.co.jp/2001/entry/00076/LineMon/rsmon_src/rsmonicon.fr) — Resource · 272 B

### More from Qute (1)

- [LineMon/readme.html](http://wwgp.qute.co.jp/2001/entry/00076/LineMon/readme.html) — Original document · 6.6 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| LineMon.zip | `6e2c1d41e9da1c0c7531bde2ba3bee8fb5b3505692da9556fbb3a97109c425e9` |
| RSMon.fx | `9da29b4e709b08084cde85dd6e79303b6fa5cfcaaca6482a0ccf2fec94440b87` |
| rsmonicon.fr | `81aef232b57602324e6adb78ea3acf1039ffa58d67d94711a8f3b87b71d92d01` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part B](http://wwgp.qute.co.jp/2001/entry2001b.zip)

## English reading copies

- [LineMon/readme.html](#linemon-readme-html)

<a id="linemon-readme-html"></a>

### LineMon/readme.html

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00076/LineMon/readme.html) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Line Monitor  
akizuki dentsuu shou sei  
RS232C Line Monitor Kit  
Mobile Monitor System  
Concept  
The RS232C line monitor kit sold from Akizuki Electronics Co., Ltd. is now running a monitor as a host.  
This kit can be changed to the firmware to connect to WonderSwan, and the very small mobile line monitor system was configured by making a monitor application.  
Change of Line Monitor Kit Firmware  
RS232C line monitor kit is 115200/57600bps and is not able to communicate with WonderSwan.  
Then, we changed the firmware to be sent to the source file and the communication at 38400bps is returned.  
The following are the corrected parts.  
Rs232def.asm: Line 325  
ldi Tp\_main,0x09 ; ; 57600bps=9  
↓  
ldi Tp\_main,0x0E ; ; 38400bps=14  
The speed of communication can be changed to 115200/38400bps with the above modification.  
Software  
When you start the line monitor application, first communicate with the RS232C line monitor kit. If you can communicate normally, it will start in line monitor mode, but if the communication fails (not connected), it will be launched in test mode.  
Test mode receives signals from the serial device connected to WonderSwan, but monitors it, you can’t monitor the static communication. It is basic to connect and use RS232C line monitor kit.  
The screen of the line monitor application is the menu with the left half of the two lines above, and the right half is fixed to the line status display, and the other part is the display screen of the monitored log.  
The menu scrolls up and down the cursor key, and then confirms with the A button.  
Menu  
Monitor Speed Setting  
Switch the monitor speed to 4800/9600/19200bps.  
In test mode, it becomes 9600/36800bps  
Start Monitor  
Start the monitor. Exit with B.  
Line status acquisition  
Get and display line status.  
Monitor Log Display  
Displays the data you monitored.  
Save  
Save the monitored data to the file.  
Exit  
End your application.  
The monitor data is displayed in the monitor log display of the menu.  
The key input in the monitor log display is as follows.  
Keys in log display  
X1  
1-line scroll down  
X3  
1-line scroll up  
Y1  
10 Lines Scroll Down  
Y3  
10 Lines Scroll Up  
Y2  
Jump to the end of the log  
Y4  
Jump to the top of the log  
A  
susumu /ASCII  
B/START  
Log display end  
source file (rsmon\_src.zip)  
wrapper.ss.com/ssmon\_bin.zip \[rsmon\_bin.zip\]  
About the author  
Katsutoshi Takahashi (Takahashi)  
MAIL:tokoya@mars.dti.ne.jp  
Website: www.mars.dti.ne.jp/tokoya

---

[← WWGP catalogue](../README.md)
