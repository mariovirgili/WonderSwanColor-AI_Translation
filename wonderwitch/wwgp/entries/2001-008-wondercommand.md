# WonderCommand

**WonderWitch Grand Prix 2001, entry No. 8**

Nanashino

> A command utility for WonderWitch. The submission separates the main program, source and documentation. The program uses wc.fx and wc.cfg.

*Open · 1 FX*

## Download from Qute (original archive)

- [wc.lzh](http://wwgp.qute.co.jp/2001/entry/00008/wc.lzh) — Original package · 5.8 KiB
- [doc.lzh](http://wwgp.qute.co.jp/2001/entry/00008/doc.lzh) — Original package · 182.9 KiB
- [src.lzh](http://wwgp.qute.co.jp/2001/entry/00008/src.lzh) — Original package · 6.4 KiB

### Individual WonderWitch files (1)

A single FX file may need other resources. The original package keeps the files together.

- [wc/wc.fx](http://wwgp.qute.co.jp/2001/entry/00008/wc/wc.fx) — FX · 14.7 KiB

### More from Qute (1)

- [doc/README.htm](http://wwgp.qute.co.jp/2001/entry/00008/doc/README.htm) — Original document · 5.9 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| wc.lzh | `03a74879f91a26921f710ede2b4235a6c3b3878fddd699aeedf4b789bd45176c` |
| doc.lzh | `a7512c2f191073a7875ce09a1d07151cd53016fe43fe3a0a846ba8a293469f7c` |
| src.lzh | `7f0aad762ed7257cd670c1e055b85652ba799e2ec5d08e18df51c7c07baac603` |
| wc.fx | `685182a6f0b8a0d13459bc045f60a15db43dd46ecbed685b0cd684de1fd99edb` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part A](http://wwgp.qute.co.jp/2001/entry2001a.zip)

## English reading copies

- [doc/README.htm](#doc-readme-htm)
- [doc/exthw.htm](#doc-exthw-htm)

<a id="doc-readme-htm"></a>

### doc/README.htm

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00008/doc/README.htm) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

WonderCommand  
WonderCommand  
About the author  
Handle  
Nanashino  
Email  
nanashi@yk.rim.or.jp  
Website  
Non-Sold  
http://www.yk.rim.or.jp/~nanashi/  
How to use  
Installation  
Use TransMagic to transfer wc.fx and wc. \[wc.cfg\]  
wc. sqg is not a WonderWitch transfer format, so it is a dialog to convert to the transfer format \[wc.cfg\]  
You will see the same transfer as it is.  
Startup method  
Please start "Wonder Command" from the shell (Meg, etc.).  
Infrared signal transmission  
X1-X4,Y1-Y4,A, B button  
The infrared signal corresponded with "•" on the keymap is sent.  
The setting of the keymap can send different infrared signals simultaneously.  
Infrared signal transmission  
Example) Infrared signal FWDA,FWDC is sent when X1 button is pressed.  
Infrared signal  
Movement (of the body)  
Notes  
MES1  
Send Message1  
MES2  
Send Message2  
MES3  
Send Message3  
FWDA  
Port A motor rewritable  
Key Repeat  
FWDB  
Port B motor rewritable  
FWDC  
Port C motor revolve  
RVSA  
Reversing the motor of port A  
RVSB  
Reversing the motor of the port B  
RVSC  
Reversing the motor of the port C  
PRG1  
Run program 1  
PRG2  
Run program 2  
PRG3  
Run program 3  
PRG4  
Run program 4  
PRG5  
Run program 5  
PRGS  
Ends running program  
BEEP  
Sound Beep  
Keymap changes  
After you press START, select X2 and X4 button to select 0 to 9 and press A button.  
If you press START, the selection will be canceled.  
End method  
After you press START, select EXIT and press A button.  
If you press START, the selection will be canceled.  
Key Map Settings  
by changing wc. sg file using text editor on PC \[wc.cfg\]  
Change the keymap.  
Please change to the robot to remote control.  
16 "0" ( · ), "1" ( •) is a key map for one pair in 10 lines.  
The order of description is the same as the keymap layout displayed during WonderCommand startup.  
The key map for a set is stored in the key map of 0 to 9 in the order of description.  
If the description is less than 10 pairs, all subsequent keymaps are filled with "0".  
If the line is not "0" or "1" (without characters), the comment will be treated.  
If the wc. sg file cannot be opened when the "Wonder Command" is launched \[wc.cfg\]  
The default keymap is used.  
Key Map Settings  
Sleep mode  
"Mono Mode Menu" (see "WonderWitch Instruction Manual" "3.4.2 Monitor Mode Menu")  
Move to sleep mode when you press the key input for the Sleep time set in "Setup menu".  
(except when keymap changes)  
Enter any key and return from sleep mode.  
System requirements  
Supported hardware  
WonderSwan  
WonderSwan Color  
OS version  
1.0.3  
1.1.0  
Other information  
Extended Hardware Required  
Concept  
LEGO MindStorms ROBOTICS INVENTION SYSTEM  
Remote control with WonderSwan.  
Highlights  
Expanded Hardware  
Miniaturization (storage in WonderWave case) and power saving (microcomputer Idle Mode)  
Power consumption is suppressed by power saving.  
Shell (Meg)  
When running Wonder Command  
Sleep  
Key operation wait  
Sleep  
Key operation wait  
Infrared signal transmission  
WonderSwan + Extended Hardware  
39\[mW\]  
41\[mW\]  
41\[mW\]  
44\[mW\]  
71\[mW\]  
WonderSwan Only  
37\[mW\]  
39\[mW\]  
-  
-  
-  
WonderSwan Color + Extended Hardware  
71\[mW\]  
81\[mW\]  
76\[mW\]  
87\[mW\]  
124\[mW\]  
WonderSwan Color Only  
68\[mW\]  
78\[mW\]  
-  
-  
-

<a id="doc-exthw-htm"></a>

### doc/exthw.htm

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

WonderCommand: Extended Hardware  
WonderCommand: Extended Hardware  
Hardware  
The figure below is the schematic of the extension hardware.  
D1 is suitable for infrared LED.  
D2 is also used as an indicator so it is not suitable LED.  
The connection with WonderSwan uses the connector removed from WonderWave.  
By connecting infrared LEDs to two ports, the ports are suppressed.  
(One side is shared with LEDs for indicators)  
Circuit diagram  
Click to enlarge.  
Bill of materials  
Type  
Product name  
Quantity  
Sign  
Notes  
Microcomputer  
AT90S2323-10  
\*1  
1  
U1  
LED  
Infrared LED TLN115  
1  
D1  
Red LED  
1  
D2  
oscillation  
Ceramic oscillator 4.00MHz  
1  
X1  
Resistance  
100  
2  
R1,R2  
1.1K  
1  
R3  
10K  
1  
R4  
Capacitor  
0.01U  
1  
C1  
0.1U  
1  
C2  
47U 16V  
1  
C3  
Connector  
1  
What is removed from the Wonder Cube  
Case (container)  
1  
(circuit) board  
1  
\*1  
AT90LS2323-4 (2.7~6.0V)  
I need to use it, but I can not get -4 items, so I can use -10 items  
I use it.  
Parts placement/route diagram of extended hardware (Figure seen from the component surface).  
C2 is implemented on the solder side.  
The blue wire in the figure is wired on the board using thick wire (such as lead wire of the parts that are too cut),  
UEW (Polyur-Coronous Wire) is used for thin green lines,  
The thick green line is an aerial wiring.  
Parts placement/route diagram  
Click to enlarge.  
Picture of the extended hardware substrate.  
Connector and LED wiring are airborne wiring.  
Substrate (part surface)  
Board (hander surface)  
I put the board in WonderWave case.  
Board (with case)  
firmware  
Mykon firmware.  
Source and HEX files (2,610 bytes)  
Serial Receiver  
The following figure is the timing of receiving serial signals (9600bps) from WonderSwan.  
The received data column (0x55,0xFF,0x00...) is stored in the buffer (32byte).  
Serial (9600bps) reception operation timing  
When the microcomputer is Idle Mode, the timer interrupt is disabled and the external interrupt is Enabled.  
When "PB1" is "High", the microcomputer will move to Active, and the timer interrupt becomes Enable and the external interrupt becomes Disable.  
We use timer interrupt (about 13us) to process serial reception.  
"PB1" becomes "High".  
When "High" is set, check the "start bit" wait for 1/2 bit (interrupted 4 times).  
After confirming "start bit", each bit is processed at intervals of 1 bit (interrupted 8 times).  
When the processing to "stop bit" is finished, the following "PB1" will be "High".  
Infrared serial transmission  
The following figure is the transmission operation timing of infrared serial (2400bps, 38KHz modulation).  
Sends data columns stored in buffers (32bytes) (0x55,0xFF,0x00...).  
Serial (2400bps,38KHz modulation) transmission operation timing  
We process serial transmission using timer interrupt (about 13us).  
High andLow are repeatedly generated 38.4KHz conveyance waves alternately in the interrupt process.  
1bit is processed by interrupt 32 times (about 417us).  
Idle Mode  
If the buffer (32byte) is empty, and the buffer is not received serially  
Microcomputer migrates to Idle Mode and reduces power consumption.  
To trigger the serial signal from WonderSwan and migrate to Active.  
Back

---

[← WWGP catalogue](../README.md)
