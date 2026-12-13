# RS-232C Communication Test

**WonderWitch Grand Prix 2001, entry No. 27.3**

Katsuhiro Shishido

> A serial communication test utility for checking the link used by the Othello project.

*Open*

## Download from Qute (original archive)

- [wwcomm.EXE](http://wwgp.qute.co.jp/2001/entry/00027.3/wwcomm.EXE) — Self-extracting EXE · 125.7 KiB

### More from Qute (1)

- [wwcomm/readme.txt](http://wwgp.qute.co.jp/2001/entry/00027.3/wwcomm/readme.txt) — Original document · 2.4 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| wwcomm.EXE | `138766deac8bd84f5be58343125bc4b0b664508213a1b7db8e5cdd16b2894003` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part A](http://wwgp.qute.co.jp/2001/entry2001a.zip)

## English reading copies

- [wwcomm/readme.txt](#wwcomm-readme-txt)

<a id="wwcomm-readme-txt"></a>

### wwcomm/readme.txt

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00027.3/wwcomm/readme.txt) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

RS-232C Communication Test  /  readme.txt  
English reference translation  /  WWGP 2001-27.3

\<Title\>  
RS-232C Communication Test

\<Contents\>  
Send and receive data between WonderSwan and PC via 232C communication.  
PC-PC communication is possible, if there are two COM ports on PC, one PC  
But OK.  
To simulate whether data is successfully interacted between the WS  
Created. VisualC++/MFC was used for development.

\<System requirements\>  
&nbsp;Windows98/Me

\<Controls\>  
Start the COM1. TransMagic  
If the connection is, the tool is cut because it fails to open  
sai. Click the witch icon to connect/disconnect easily.  
(I know recently, this is useful)  
The communication port setting is 38400 by default, but it is changed to 9600.  
If you want to change the menu bar settings. COM port is 3 ports  
The menu bar is updated with the communication port.  
Write a string in the edit box for sending, and if you click the send button  
Data will be sent. Sends a thru character enclosed with \[\] other than text characters  
can. In \[\], aligns one or more digits. 3 characters  
If above, send two characters from the beginning as a single bytes. For example  
\[01234\] string is sent as 0x01,0x23,0x04.  
In the receiving data display section, the hidden character will display the two-digit magnitude in \[\]  
. 0x01,0x23,0x04 data is displayed as \[01\]\[23\]\[04\].  
'\['\] if you send the '', '' before '' as "\\\['. '\[’  
'\]' is sent as a bracket itself. Therefore, '\]  
If not, you don’t need to escape with '\\'. '\\' is esque  
- This is a special character. It is used to send special characters as alphabetic characters.  
(Only three special characters in this program are \\\[\])  
Not supported for kanji transmission.

\<Technical information\>  
data reception, create new threads, and do this thread only  
. Once the data is received, you can make a user-defined window message  
You are notified that you have received data by sending to thread.  
Because the kanji can be sent and received in susumu moji, the kanJI is correct in the receiving box  
I can't see it. However, from the purpose of this program  
It is not a problem. It is possible to show kanji  
I think it’s not too supple. If you need it, add it to the sauce  
dummy. In fact, asked by a friend, and this is the reason for the RS-232C  
I have created a program that is not used at all.  
It is. It is said that it is also a story of December.

\<I\>  
Katsuhiro Shishido  
Lives in Tamiko-cho, Tobetsu-cho, Ishikari-gun, Hokkaido  
Graduated from Department of Mechanical Engineering, Hokkaido Institute of Technology (Hydraulic Dynamics Laboratory)

---

[← WWGP catalogue](../README.md)
