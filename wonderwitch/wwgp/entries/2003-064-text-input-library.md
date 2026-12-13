# Text Input Library

**WonderWitch Grand Prix 2003, entry No. 64**

Ichiro Mitsuhashi · Library

> A reusable library for typing characters on the WonderSwan screen.

*Challenge · WonderSwan / WonderSwan Color · 1 FX*

## Download from Qute (original archive)

- [txtinput.lzh](http://wwgp.qute.co.jp/2003/entries/entries/00064/txtinput.lzh) — Original package · 7.3 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| txtinput.lzh | `8a397b5d4fb689ad3c107107e246ed90c53567664efae611a645949fea7e9c11` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2003/entries/index.html)
- [Collection ZIP · 2003 · All entries](http://wwgp.qute.co.jp/2003/entries/wwgp2003entry.zip)

## English reading copies

- [txtinput/man/README.htm](#txtinput-man-readme-htm)

<a id="txtinput-man-readme-htm"></a>

### txtinput/man/README.htm

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Character input library Instruction manual  
Character input library Instruction manual  
Title  
Text Input Library  
Genre  
Library  
System requirements  
WonderSwan, WonderSwan Color (FreyaOS V1.2.0)  
Overview  
This is a library for character input on WonderSwan.  
Installation  
Copy txtinput.h to include folder in the WWitch folder, and txtin put.lib to lib folder.  
How to use  
To use the library, write #include\<txtinput.h\> at the top of the program source.  
When compiling, add options like -ltxtinput, link the library.  
Function Specifications  
text\_input\_ank() (one-byte character input function)  
Format  
unsigned char text\_input\_ank(unsigned char text);  
Features  
text defines a single byte character.  
Wait for the key input when the function is called, from the key inputted as text value, it returns a 1byte character according to the table below.  
X4 X2  
← →  
X1↑  
X3↓  
·  
·  
·  
·  
·  
·  
·  
·  
·  
·  
·  
·  
·  
·  
·  
·  
·  
·  
·  
·  
·  
·  
·  
·  
·  
·  
·  
·  
·  
·  
·  
·  
!  
"  
\#  
$  
%  
&  
'  
(  
)  
\*  
+  
,  
-  
.  
/  
0  
1  
2  
3  
4  
5  
6  
7  
8  
9  
:  
;  
\<  
=  
\>  
?  
@  
A  
B  
C  
D  
E  
F  
G  
H  
I  
J  
K  
L  
M  
N  
O  
P  
Q  
R  
S  
T  
U  
V  
W  
X  
Y  
Z  
\[  
\\  
\]  
^  
\_  
\`  
a  
b  
c  
d  
e  
f  
g  
h  
i  
j  
k  
l  
m  
n  
o  
p  
q  
r  
s  
t  
u  
v  
w  
x  
y  
z  
{  
\|  
}  
~  
·  
Note  
If you press the key other than X1~4, return the given character as it is.  
If a character is not present in the table, it is not defined.  
The top and bottom of the table, the right and left are connected respectively. (Looping)  
The model dependent characters of WonderWitch are displayed for the upper and lower right of the table. See P.169 in WonderWitch manual.  
Example  
Press X3 to return 'a' when 'A' is specified in text  
When you specify '@' in text, press X4 and return '\_'  
text\_input\_sjis() (2-byte character input function)  
Format  
unsigned int text\_input\_sjis(unsigned int text);  
Features  
text defines two bytes.  
Wait for the key input when the function is called, from the key inputted as text value, follow the table below, return two bytes.  
X4 X2  
← →  
X1↑  
X3↓  
Ah  
i  
Indicates speculation  
Eh?  
Oh! (expression of slight surprise)  
Indicates a question  
Did  
ku  
Remind me  
Doing  
-ness  
And  
Be  
So  
so  
Did  
chi  
Indicates two contrasting actions  
You said  
If  
Don't  
At  
Not  
Right?  
no  
Indicates sentence topic  
hi  
fu  
To  
ho  
Come now  
mi  
Unh  
No!  
Too  
Such things as ...  
yu  
Hey  
Probably  
Understood  
Verb-forming suffix  
re  
Six  
Indicates emphasis  
Hiragana "wi" (historical kana)  
Hiragana "we" (historical kana)  
Indicates direct object of action  
Yes  
Long-vowel mark  
×  
×  
×  
×  
×  
Indicates the subject of a sentence  
gi  
gu  
Ugh  
go  
If it is not ...  
Will not  
S (pluralizing suffix)  
ze  
Indicates command  
Be  
ji  
zu  
At  
But  
×  
×  
×  
×  
×  
If ... then  
bi  
bu  
be  
bo  
×  
×  
×  
×  
×  
×  
×  
×  
×  
×  
×  
×  
×  
×  
×  
×  
×  
×  
·  
,  
a  
i  
u  
e  
o  
×  
×  
×  
×  
×  
×  
×  
×  
×  
×  
×  
×  
tsu  
×  
×  
×  
×  
×  
×  
×  
Apiece  
pi  
pu  
pe  
po  
×  
×  
×  
×  
×  
ya  
yu  
yo  
×  
×  
×  
×  
×  
wa  
×  
×  
×  
×  
...  
.  
Ah  
A  
u  
e  
o  
ka  
ki  
ku  
Indicates the subject of a sentence  
ko  
sa  
B  
su  
CL  
G  
ta  
chi  
tsu  
te  
G  
na  
D  
nu  
ne  
no  
C  
hi  
fu  
F  
E  
For real  
E  
mu  
me  
mo  
ya  
yu  
I  
A  
Re-  
ru  
D  
B  
wa  
Katakana "wi" (historical kana)  
Katakana "we" (historical kana)  
wo  
Some  
-  
¥  
×  
×  
dj  
×  
×  
(but) what about (the) ...  
gi  
gu  
Ugh  
go  
The  
The  
S (pluralizing suffix)  
ze  
zo  
da  
ji  
zu  
de  
C  
×  
×  
×  
×  
×  
ba  
bi  
bu  
be  
bo  
×  
×  
×  
×  
×  
×  
×  
×  
×  
×  
×  
×  
×  
×  
×  
×  
×  
×  
~  
"  
a  
i  
u  
To  
o  
ka  
×  
×  
Indicates the subject of a sentence  
×  
×  
×  
×  
×  
×  
×  
×  
tsu  
×  
×  
×  
×  
×  
×  
×  
Pas (ballet step)  
pi  
pu  
pe  
Point (unit of type measurement)  
×  
×  
×  
×  
×  
ya  
yu  
yo  
×  
×  
×  
×  
×  
wa  
×  
×  
×  
×  
=  
"  
Note  
If you press the key other than X1~4, return the given character as it is.  
If a character is not present in the table, it is not defined.  
The top and bottom of the table, the right and left are connected respectively. (Looping)  
The sections that are x in the table are skipped. See the example below.  
Example  
When you tap 'A' in text, press X2 and return 'I'  
Press X3 to return 'na' when you specify '' in text  
Sample Program  
WonderSwan is a software to type characters on the screen.  
Operation method (cursor moving state)  
START  
program End  
X1~4  
Move Cursor  
A  
Enter the character selection state  
B  
Erase the character at the cursor position  
Y4  
Change the input mode and the temporary name (two-byte characters) input mode  
Operation method (character input state)  
START,B  
Getting out of the character selection state, enter the cursor moving state  
X1~4  
Select character (see table in the above function specification for key operation)  
A  
Set the character and exit the character selection state, and then set the cursor one  
maker fujiwara  
ichiroh@ichiroh.com  
http://ichiroh.com/soft/  
(C) 2003 ICHIROH SOFT

---

[← WWGP catalogue](../README.md)
