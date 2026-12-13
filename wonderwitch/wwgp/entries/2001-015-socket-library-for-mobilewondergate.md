# socket Library for MobileWonderGate

**WonderWitch Grand Prix 2001, entry No. 15**

Naga (Ryujin Naga)

> A developer library for network sockets through MobileWonderGate. The package includes headers and the library.

*Open*

## Download from Qute (original archive)

- [mwgate.zip](http://wwgp.qute.co.jp/2001/entry/00015/mwgate.zip) — Original package · 11.4 KiB

### More from Qute (1)

- [mwgate/README.txt](http://wwgp.qute.co.jp/2001/entry/00015/mwgate/README.txt) — Original document · 1.1 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| mwgate.zip | `38efc663d586b46092b9a156296fda89cb87036dcf6f8d51c09a1aab64082840` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part A](http://wwgp.qute.co.jp/2001/entry2001a.zip)

## English reading copies

- [mwgate/README.txt](#mwgate-readme-txt)
- [mwgate/mwgate.txt](#mwgate-mwgate-txt)

<a id="mwgate-readme-txt"></a>

### mwgate/README.txt

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00015/mwgate/README.txt) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

socket Library for MobileWonderGate  /  README.txt  
English reference translation  /  WWGP 2001-15

\[Title\]  
socket Library for MobileWonderGate

\[About the author\]  
Handle : Naoga (Ryujin Nagara)  
Title : Kazuo Adachi  
Copyright © 2019 Att Global.net. All Rights Reserved. \[nagaw@attglobal.net\]  
WWW : http://www.netpassport.or.jp/~wnagaw/

\[How to use\]  
1. Create a program using socket  
2.link mwgate.lib to program  
3. Run the program created with WonderSwan connected MobileWonderGate

\[System requirements\]  
Model : Wonders One, WonderSwan Color  
OS Version : No problem  
NTT DoCoMo MobileWonderGate

\[Concept\]  
The socket library that provides Internet access using MobileWonderGate.

BSD sockets by providing a library of torrents, Internet systems from other OS  
Create a library prioritizing that the application can easily be transplanted.

\[Highlights\]  
Finally, BSD socket and 100% compatible were gone, but most functions  
If you are not emphasizing compatibility, the basic socket program is, and the port is  
It seems possible.

\[Technical notes\]  
I wanted to take the IL(Indirect Library) format, but I could use the BSD socket type.  
To provide a library function, you need to have a modified memory area inside the IL  
Yes, it is said that it is impossible on the structure of the IL, to give up the static library format.

<a id="mwgate-mwgate-txt"></a>

### mwgate/mwgate.txt

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

socket Library for MobileWonderGate  /  mwgate.txt  
English reference translation  /  WWGP 2001-15

/\*\*  
&nbsp;\* MobileWonderGate Network Communication Library  
&nbsp;\*      copyright 2000-2001, by Naga(nagaw@attglobal.net)  
&nbsp;\*  
&nbsp;\* $Id$  
&nbsp;\*  
&nbsp;\* $Log$  
&nbsp;\*/

1.\[socket Library for MobileWonderGate\]

The socket library that provides Internet access using MobileWonderGate.

BSD sockets by providing a library of torrents, Internet systems from other OS  
Create a library prioritizing that the application can easily be transplanted.

2.\[Basic Function\]

Basic command functions for using MobileWonderGate.

A) mwgate\_open - Open MobileWonderGate

: int mwgate\_open(int speed);  
Argument : speed - speed of communication port (COMM\_SPEED\_9600 or COMM\_SPEed\_38400)  
MWG\_ERROR = fatal error occurs.  
0 = Turn on MobileWonderGate.  
Other = version of MobileWonderGate.  
(e.g.\> 0x31 0x30 = Ver.1.0)  
Description : Open and communication timeout (either transmission and reception -1) setting of the communication port.  
Send MobileWonderGate  
Please set the communication speed basically COMM\_SPEED\_9600.

B) mwgate\_close - MobileWonderGate close

: mwgate\_close(void);  
Argument : None  
MWG\_ERROR = fatal error occurs.  
0 = MobileWonderGate Cutting Machine.  
Description : Submit the MobileWonderGate command.  
Close communication ports.  
Even if an error occurs, the communication port is closed force.

mwgate\_status - Find out the status of MobileWonderGate

: mwgate\_status(void);  
Argument : None  
MWG\_ERROR = fatal error occurs.  
0x02 = MobileWonderGate 's 's  
0x03 = PPP is running (the phone is connected).  
Description : Send command to check the current status of MobileWonderGate.

d) mwgate\_check\_pdc - Find the connected phone

: int mwgate\_check\_pdc(void);  
Argument : None  
MWG\_ERROR = fatal error occurs.  
BYTE = Mobile phone connection status.  
0x00 = The phone is connected correctly.  
0x01 = Talking.  
0x02 = out of range.  
0x03 = Mobile phone is not connected.  
Top BYTE = Received Radio Level. (0~15)  
Description : Send command to check the status of your phone connected to MobileWonderGate.

mwgate\_set\_ppp - PPP Login Info

: char far \*user, char far\*pass);  
Argument : user - user ID string for PPP login.  
pass - password string for PPP login.  
MWG\_ERROR = fatal error occurs.  
1 = PPP login information setting successfully.  
0 = Failed to set up login information for PPP.  
Description : Send command to set user authentication information to use in PPP login.

f) mwgate\_set\_dns - DNS server configuration

: : t mwgate\_set\_dns(struct in\_addr far \*dns1, struct in\_adr far \*Dns2);  
Argument : dns1 - IP address of primary DNS server.  
dns2 - The IP address of the secondary DNS server.  
MWG\_ERROR = fatal error occurs.  
1 = DNS server settings successfully.  
0 = failure to set up a DNS server.  
Description : Send command to set the DNS server to use.  
However, if the PPP of the provider is automatically set up DNS server,  
Prioritize the provider settings.

G) mwgate\_dialup - connect the phone line and start PPP

: char far \*tel);  
Argument : tel - the phone number to the destination.  
MWG\_ERROR = fatal error occurs.  
0x00 = connect the phone line. Success in PPP’s negotization.  
Others = Reason for cutting.  
0x01 = No response from the phone.  
0x02 = Talking.  
0x03 = Re-dial regulation.  
0xF0 = The communication is disconnected.  
0xFF = Not connected to the phone.  
Description :

h) mwgate\_hangup - ending PPP, disconnect the phone

: void : mwgate\_hangup(void);  
Argument : None  
MWG\_ERROR = fatal error occurs.  
Others = Reason for cutting.  
Description :

3.\[socket function\]

BSD socket-like Internet access functions.

A) inet\_addr - Convert strings to IP addresses

Syntax  : unsigned long inet\_addr(char far \*cp);  
Argument : cp - a string that converts to IP address.  
INA\_NONE = failure to convert to IP address. (Includes characters other than ".")  
Other = Value converted to IP address string.  
Description : The IP address of the return value is Network-Byte order.

B) inet\_ntoa - convert IP address to string

char far \* inet\_ntoa(unsigned long in);  
Argument : in - IP address to convert to string.  
Return value : Pointer to a string representing an IP address.  
Description : The IP address to convert should be Network-Byte order.

c) gethostbyname - Get IP Address

struct hostent far \* gethostbyname(char far \*name);  
Argument : name - the name of the host to get the address.  
NULL = Fail to get an address.  
Other = pointer to the structure of address information.  
Description :

D) connect - socket connection

: 'int connect(int s, struct sockaddr far \*name, int namelen);  
: s - Socket to connect.  
name - Pointer to the destination address structure.  
namelen - the size of the address structure to which the connection is addressed.  
MWG\_ERROR = fatal error occurs.  
1 = success in the connection of sockets.  
0 = Failed to connect sockets.  
Description :

) sv\_line - data reception (one line only)

: 'int '', 'into ', });  
: s - Socket to receive.  
buff - pointer of buffer to receive data.  
len - the size of the buffer received.  
flags - Send option flags. (Not used)  
MWG\_ERROR = fatal error occurs.  
-1 = Receive error. (No data to be received)  
Other = length of received data.  
Description : The buffer size can be specified up to MWG\_RECV\_BUFF.

F) sv - data reception

: 'int s', 'char far 'buff', });  
: s - Socket to receive.  
buff - pointer of buffer to receive data.  
len - the size of the buffer received.  
flags - Send option flags. (Not used)  
MWG\_ERROR = fatal error occurs.  
-1 = Receive error. (No data to be received)  
Other = length of received data.  
Description : The buffer size can be specified up to MWG\_RECV\_BUFF.

G) send - data transmission

: 'int send(int s, char far \*buff, int len, int flags);  
: s - Socket to send.  
buff - pointer to the buffer of the data to be sent.  
len - the length of the data to be sent.  
flags - Send option flags. (Not used)  
MWG\_ERROR = fatal error occurs.  
-1 = Send error.  
Other = length of the data you sent.  
Description :

H) socket - Create socket

: int socket(int af, int type, int protocol);  
: af - COMMUNICATION NAME. (PF\_INET fixed. Not used)  
type - Socket type. (SOCK\_STREAM fixed. Not used)  
protocol - IP protocol. (IPPROTO\_static. unusable)  
MWG\_ERROR = fatal error occurs.  
-1 = failed to create socket.  
Other = Created socket.  
Description :

I) soclose - close socket

: 'int soclose(int s);  
Argument : s - socket to close.  
MWG\_ERROR = fatal error occurs.  
1 = success in the socket close.  
0 = Failed to close socket.  
Description :

4.\[Logging function\]

Functions to store the mobileWonderGate communication log.

mwgate\_openLog - Start recording the communication log

void mwgate\_openLog(long lLogSize);  
Argument : lLogSize - Log size. (BYTE unit)  
Return value : None  
Description : Create() files in the specified size/128, and start logging.  
The output log file name is fixed "/ram0/mwgate.log".

B) mwgate\_closeLog - ending the logging

void mwgate\_closeLog(void);  
Argument : None  
Return value : None  
Description :

---

[← WWGP catalogue](../README.md)
