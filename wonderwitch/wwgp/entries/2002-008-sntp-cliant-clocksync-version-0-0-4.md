# SNTP Cliant ClockSync Version 0.0.4

**WonderWitch Grand Prix 2002, entry No. 8**

ryuk · Internet utility

> A network time client that synchronizes the clock using SNTP.

*Tools · 1 FX · 1 FR*

## Download from Qute (original archive)

- [cs004.lzh](http://wwgp.qute.co.jp/2002/entry/00008/cs004.lzh) — Original package · 26.7 KiB

### Individual WonderWitch files (2)

A single FX file may need other resources. The original package keeps the files together.

- [cs004/sntp.fx](http://wwgp.qute.co.jp/2002/entry/00008/cs004/sntp.fx) — FX · 22.3 KiB
- [cs004/src/icon.fr](http://wwgp.qute.co.jp/2002/entry/00008/cs004/src/icon.fr) — Resource · 272 B

### More from Qute (1)

- [cs004/readme.txt](http://wwgp.qute.co.jp/2002/entry/00008/cs004/readme.txt) — Original document · 9.2 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| cs004.lzh | `2a51d0b4d961c5269e8494b6cdf55a697d43d797c7cc92fa5069f54a368310e9` |
| sntp.fx | `f270064bfa10792d2f5e1f7a067658cd75ad0604f2e7e5c731bace16a86c619d` |
| icon.fr | `ecd91a09ffa9b0d235e3dd68c08454bdff906101ed9e2cb4c6b04a935de8881d` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2002/allworks.htm)
- [Collection ZIP · 2002 · Tools](http://wwgp.qute.co.jp/2002/entry/wwgp2002_tool_entry.zip)

## English reading copies

- [cs004/readme.txt](#cs004-readme-txt)
- [cs004/src/subcsdmc/readme.txt](#cs004-src-subcsdmc-readme-txt)

<a id="cs004-readme-txt"></a>

### cs004/readme.txt

[Original on Qute](http://wwgp.qute.co.jp/2002/entry/00008/cs004/readme.txt) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

SNTP Cliant ClockSync Version 0.0.4  /  readme.txt  
English reference translation  /  WWGP 2002-8

\---------------------------------------------------------------------------------------------------------------------------------------  
※Width ∞ / Tab 4

&nbsp;&nbsp;&nbsp;&nbsp;Clock Sync Ver 0.0.4  
&nbsp;&nbsp;&nbsp;&nbsp;Copyright (C) 2001 ryuk

\---------------------------------------------------------------------------------------------------------------------------------------

\*Overview

By interacting with the NTP server via the Mobile WonderGate, set the date and time automatically.  
It is possible to set the time almost accurate easily at about tens of yen per time.

\---------------------------------------------------------------------------------------------------------------------------------------

\*System requirements

WS, WSC  
MOBILE CHARGE  
	WgIL 1.01  
FreyaOS 1.1.4 or higher  
NTT DoCoMo mobile phone (F-mount is not available)  
\* The operation confirmation is performed by SO502i.

\---------------------------------------------------------------------------------------------------------------------------------------

\* Before moving

ppp. sntp. sntp.. After editing snt p..... \[ppp.cfg, sntp.cfg, /ram0/\]  
Connect to the default NTP server via mopera even if no files are found.

\---------------------------------------------------------------------------------------------------------------------------------------

\* Key operation description

There is no key operation to describe. It is about to press START button at the end.

\---------------------------------------------------------------------------------------------------------------------------------------

\* Error Code Table

\* Error code during dial-up

0xFF000000 WgIL Initialization Error  
0xFE000000 WG error while running  
0xFE010000 WG start processing serial transfer bizzy  
0xFE020000 WG start processing serial transfer timeout  
0xFE030000 WG-start processing serial transfer reception data overrun  
0xFE040000 WG Startup Process Serial Transfer Cancel  
0xFE050000~0xFE05FFFF WG startup error (undefined)  
0xFD000000 PPP setting WG error  
0xFD010000 PPP setting processing serial transfer bizzy  
0xFD020000 PPP setting processing serial transfer timeout  
0xFD030000 PPP setting processing serial transfer reception data overrun  
0xFD040000 PPP setting processing serial transfer cancellation  
0xFD050000~0xFD05FFFF PPP setting error (undefined)  
0xFC000000 Connection processing Unresponsive  
0xFC010000 Contact Us  
0xFC020000 Connection processing Responsible for regulator\*  
0xFC030000 Connection processing Cutting (normal)  
0xFC040000 Connection processing Cutting (ID/sampling authentication failure)  
0xFC050000 Disconnected during connection process (ID/n is successful)  
0xFC060000 In connection processing Cutting (LCP cut from remote)  
0xFC070000 Disconnected (cut by LCP re-transmission over)  
0xFC080000 Disconnecting (Other cutting)  
0xFC090000 WG error during connection processing  
0xFC0A0000 Serial transfer bizzer  
0xFC0B0000 Serial transfer timeout  
0xFC0C0000 Serial transfer reception data overrun during connection processing  
0xFC0D0000 Serial transfer cancellation during connection process  
0xFC0E0000~0xFC0EFFFF Connection processing error (undefined)  
0xFC0F0000~0xFC0FFFFF Connection failure (undefined)  
Other information Undefined

\*Please remember that you will see this page well:)  
If you are under the regulator, run from within minutes.

\* Error code during dial-up cutting

0xFF020000 Cutting (LCP cut from remote)  
0xFF030000 Cutting (cut by LCP re-sending over)  
0xFF040000 Cutting (Other Cutting)  
0xFF050000 Protocol Error  
0xFF060000 Serial Transfer Vegie  
0xFF070000 Serial Transfer Timeout  
0xFF080000 Serial transfer reception data overrun  
0xFF090000 Serial Transfer Cancel  
0xFF0A0000~0xFF0AFFFF Error (undefined)  
0xFF0B0000~0xFF0BFFFF WG error (cutting failure)  
0xFF0C0000~0xFF0CFFFF Failure (undefined)  
Other information Undefined

\* Error code in the intersection with NTP server

0xFF000000 Socket configuration processing Protocol error  
0xFF010000 Socket Setting Process Serial Transfer Vegie  
0xFF020000 Socket setting processing serial transfer timeout  
0xFF030000 Socket setting processing Serial transfer reception data overrun  
0xFF040000 Serial transfer cancellation during socket setting  
0xFF050000~0xFF05FFFF Socket setting error (undefined)  
0xFE000000 IP address acquisition protocol error  
0xFE010000 IP address acquisition processing serial transfer bizzy  
0xFE020000 IP address acquisition processing serial transfer timeout  
0xFE030000 IP address acquisition processing serial transfer reception data overrun  
0xFE040000 IP address acquisition processing serial transfer cancellation  
0xFE050000~0xFE05FFFF IP address acquisition error (undefined)  
0xFC000000 WG error during setting process  
0xFC010000 Protocol error during setting process  
0xFC020000 Configuring the sampling process Serial transfer bizzy  
0xFC030000 Serial transfer timeout during setting process  
0xFC040000 Serial transfer reception data overrun during setting process  
0xFC050000 Serial transfer cancellation during setting process  
0xFC060000~0xFC06FFFF Error (undefined)  
0xFB000000 If this error occurs, please contact the author with the contents of the packet.  
0xFA000000 Protocol error during packet transmission  
0xFA010000 Packet transmission processing serial transfer bizzy  
0xFA020000 Packet transmission processing serial transfer timeout  
0xFA030000 Packet transmission processing Serial transfer reception data overrun  
0xFA040000 Packet transmission processing serial transfer cancellation  
0xFA050000~0xFA05FFFF packet transmission error (undefined)  
0xF9000000 Protocol error during packet reception process  
0xF9010000 Packet receiving processing Serial transfer bizzy  
0xF9020000 In packet reception processing Serial transfer timeout  
0xF9030000 Packet receiving processing Serial transfer receiving data overrun  
0xF9040000 Packet receiving processing serial transfer cancellations  
0xF9050000~0xF905FFFF packet reception processing error (undefined)  
0xF8000000 If this error occurs, please contact the author with the contents of the packet.  
0xF7000000 2 seconds or more  
Other information Undefined

\---------------------------------------------------------------------------------------------------------------------------------------

\*Definition file  
If you use a non-mopera provider, you need to configure the provider.  
Change ppp. sqg to your environment. \[ppp.cfg\]

;--------------------------------------------------------------  
; PPP Connection Definition File  
;--------------------------------------------------------------

; • PPP connection phone number  
; If you connect via mopera, you can use blank.  
;  
\*ppp\_phonenumber =0123-(45)-6789

; • PPP Account  
; If you connect via mopera, you can use blank.  
;  
\*ppp\_acount			=YourPPPAcount

; • PPP account password  
; If you connect via mopera, you can use blank.  
; Please be careful about management because it is a plain text.  
;  
\*ppp\_acountpasswd	    =YourPPPAcountPassword

3 items are also blank and accessed via mopera.

If you want to change the setting of NTP server, please edit sntp. \[sntp.cfg\]

\*This password is also saved in plain text. If you have any problems, please go to mopera.

\---------------------------------------------------------------------------------------------------------------------------------------

\*Rebuild memo

Compiler, linker uses Digital Mars C++, make uses LSI-C86forWWkmmake.  
Because my environment is difficult to explain finely as chaos, I don’t know but I’m working hard while looking at makefile and make it to my environment.  
Attach to m(\_ \_)m

\---------------------------------------------------------------------------------------------------------------------------------------

★Known bugs

· Because it is currently in adjustment, it may not be possible to update the time well depending on NTP mackerel. In that case, use the default NTP server.

\---------------------------------------------------------------------------------------------------------------------------------------

\*Other information

If you are connected to SO UI, you will see ASYNC V42bis if you are using ASYNC D-D provider when you are using mopera.  
If you do not leave anything after a while waiting only with ASYNC, press the disconnect button on the phone and disconnect the connection and then run again.

\---------------------------------------------------------------------------------------------------------------------------------------

\*Terms and conditions

This software is freeware.  
We can re-send the distribution without contacting the creator.  
Use of the software is at the responsibility of the user. Producers, distributers, are not responsible for any results using this software.

The source of the appendix is recycled freely if you specify the source and copyright. (In that case, the above limitations will be imminated.)

\---------------------------------------------------------------------------------------------------------------------------------------

Contact

		ryuk@earth.interq.or.jp  
		http://www.interq.or.jp/earth/ryuk/

\---------------------------------------------------------------------------------------------------------------------------------------

Reference document

		RFC-1305  
		RFC-2030

Revision history

Ver 0.0.4 2002/03/16 \*. Fix a bug that was forced to close when the.. sg file is not found  
Ver 0.0.4 bata 2 2001/04/28 Fixed a date table (flat year) from January 1 of UNIXTIME module  
Ver 0.0.4 bata 1 2001.07.27 First release

<a id="cs004-src-subcsdmc-readme-txt"></a>

### cs004/src/subcsdmc/readme.txt

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

SNTP Cliant ClockSync Version 0.0.4  /  readme.txt  
English reference translation  /  WWGP 2002-8

Copy the sds.lib of Digital Mars C++ here and click make.  
Then, copy the library to the directory with makefile of ClockSync.

---

[← WWGP catalogue](../README.md)
