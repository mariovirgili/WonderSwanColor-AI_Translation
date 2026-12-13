# PS/2 Keyboard Adapter

**WonderWitch Grand Prix 2001, entry No. 77**

Katsuhisa Takahashi

> An adapter that connects a standard PS/2 keyboard to the handheld's communication port.

*Open*

## Download from Qute (original archive)

- [PS2KB.zip](http://wwgp.qute.co.jp/2001/entry/00077/PS2KB.zip) — Original package · 303.5 KiB

### More from Qute (1)

- [PS2KB/readme.html](http://wwgp.qute.co.jp/2001/entry/00077/PS2KB/readme.html) — Original document · 18.6 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| PS2KB.zip | `e7edd4ae1dc7a128dc696967035a2888e41e5e99cdfe6a12ded1bb0bc2128431` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part B](http://wwgp.qute.co.jp/2001/entry2001b.zip)

## English reading copies

- [PS2KB/readme.html](#ps2kb-readme-html)

<a id="ps2kb-readme-html"></a>

### PS2KB/readme.html

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00077/PS2KB/readme.html) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

PS/2 Keyboard Adapter  
WonderSwan  
PS2 Keyboard Protocol Conversion  
Adapter  
Concept  
The signal (synchronous serial) of the PS2 keyboard used as a general PC is converted to the communication port specification of WonderSwan (asynchronized 38400bps) and made to be easily connected.  
One-chip microcomputer (ATMEL AVR) with a built-in communication port and memory enables conversion with minimal and simple circuits.  
Not only signal conversion, but also the mode to convert the keyboard scan code to the normal ASCII code, you don’t need to convert the key code on WonderSwan side, It is possible to easily make keyboard-enabled applications.  
In addition, it is possible to send commands to the keyboard, not only from the PS2 keyboard. This enables you to control fine keyboards (LED lighting, key repeat speed).  
How to use  
The adapter is equivalent to the usual external device that is serially connected.  
So if you open the communication port normally, you can receive the key-input code as it is. The connection uses WonderWitch Attached PC Connection Cable, connect the adapter instead of PC, connect the PS2 keyboard to the adapter.  
Hardware  
The circuit of the adapter is very simple, the CLOCK signal of PS/2 is connected to the external interrupt terminal of AVR, and the signal of the cable is connected to input terminal, AVR UART input and output terminal is connected to RS232C connector via MAX232.  
Because the pull-up is built in the input port of AVR, it seems that the pull-Up resistance of CLOCK and DATA is unnecessary, but because the command transmission to the keyboard did not work in the built-in pull-up, suppose.  
Circuit diagram  
firmware  
source file (ppca\_src.zip)  
wrapper.php(pca\_bin.zip) \[ppca\_bin.zip\]  
Key Code Table  
Adapter Scan Code Mode, Translate Mode, has three output modes for extended translate mode.  
When scanning code mode, output the raw data of the PS2 keyboard as it is, and convert the scan code internally when translating mode and extended translating Mode.  
Please note that the switchover of English/E-sensitive characters when you press the sampling key is not performed at the scan code mode.  
If you want to turn on the LED when scanning code mode, you need to send the command to the adapter.  
• Key code table at translate mode •  
0  
1  
2  
3  
4  
5  
6  
7  
0  
SPACE  
0  
@  
P  
\`  
p  
1  
!  
1  
A  
Q  
a  
q  
2  
"  
2  
B  
R  
b  
r  
3  
\#  
3  
C  
S  
c  
s  
4  
$  
4  
D  
T  
d  
t  
5  
%  
5  
E  
U  
e  
u  
6  
&  
6  
F  
V  
f  
v  
7  
'  
7  
G  
W  
g  
w  
8  
BS  
(  
8  
H  
X  
h  
x  
9  
TAB  
)  
9  
I  
Y  
i  
y  
A  
\*  
:  
J  
Z  
j  
z  
B  
ESC  
+  
;  
K  
\[  
k  
{  
C  
,  
\<  
L  
\\  
l  
\|  
D  
ENTER  
-  
=  
M  
\]  
m  
}  
E  
.  
\>  
N  
^  
n  
~  
F  
/  
?  
O  
\_  
o  
DEL  
• Key code table at extended translate mode •  
8  
9  
A  
B  
C  
D  
E  
F  
0  
LCTRL(M)  
INSERT  
F1  
NUM  
Orientation/Full Angle  
LWIN  
1  
LSHIFT(M)  
END  
F2  
CAPS  
Alphanumeric characters  
RWIN  
2  
LALT(M)  
↓  
F3  
SCROLL  
Non-conversion  
WINAPP  
3  
RCTRL(M)  
PDOWN  
F4  
Change  
4  
RSHIFT(M)  
←  
F5  
Hiragana  
5  
RALT(M)  
F6  
6  
LCTRL(B)  
↑  
F7  
7  
LSHIFT(B)  
HOME  
F8  
8  
LALT(B)  
→  
F9  
9  
RCTRL(B)  
PUP  
F10  
A  
RSHIFT(B)  
PAUSE  
F11  
B  
RALT(B)  
PSCREEN  
F12  
C  
D  
E  
F  
When the extension translator mode, the code in the 0x80~0xFF range will be output in addition to the code in translator mode.  
Basically all key codes are output when you press the key, but only Ctrl, Ctrl, Alt and Ctrl will output the code when you press and release it.  
The code output when the back (M) and the left are pressed, (B) and the right are released.  
Command  
You can switch the operation mode or get the status by sending commands to the adapter from WonderSwan.  
All commands are single-byte alphabetic or number.  
Command Table  
S  
Switch to Scan Code Mode  
T  
Switch to translate mode (default)  
X  
Switch to Extended Translate Mode  
V  
Try Firmware Version  
R  
Keyboard Reset  
L  
Get LED status  
bit0 - Scroll Lock  
bit1 - Num Lock  
bit2 - Caps lock  
Returns the value added 0x30 to the bit state above.  
Thus, the return value from the adapter is the character up to '0'~'7'.  
E  
LED status setting  
Set the lower 3 bit as the LED state.  
bit0 - Scroll Lock  
bit1 - Num Lock  
bit2 - Caps lock  
When running in Scan Code mode, the key code is not changed even if this command sets the LED status.  
Translate, if the extension translate mode, the key code will change depending on the LED status setting.  
K  
Key status  
Ctrl, Ctrl, Alt, and 2 bytes.  
First byte  
bit0 - Left Ctrl  
bit1 - Left  
bit2 - left Alt  
Next byte  
bit0 - Right Ctrl  
bit1 - Right  
bit2 - Right Alt  
Returns the value added 0x30 to the bit state above.  
Thus, the return value from the adapter is the character up to '0'~'7'.  
1  
Sending 1-byte command  
Send a 1-byte command to the keyboard.  
Send the data of the first byte that you have followed to this command to the keyboard.  
It is for the purpose of the uterus and it is not necessary to use unless you try to do special things.  
2  
2 bytes command  
Send two bytes command to the keyboard.  
Send the 2 bytes of data that you have sent to this command as it is.  
This is also for the purpose of the uterus.  
About the author  
Katsutoshi Takahashi (Takahashi)  
MAIL:tokoya@mars.dti.ne.jp  
Website: www.mars.dti.ne.jp/tokoya

---

[← WWGP catalogue](../README.md)
