# Isigarki — Stone Wall

**WonderWitch Grand Prix 2003, entry No. 6**

Genjiro Iikawa · GPS navigation utility

> A GPS utility that combines position data with map images for navigation.

*Freestyle · WonderSwan Color \[PC\] · 1 FX · 1 FR*



## English patch

![Isigarki, English patch](img/Isigarki-World-WonderWitch-Program-Unl.png)

- [Isigarki (WonderWitch) (EN v0.9).bps](../../patches/Isigarki%20(WonderWitch)%20(EN%20v0.9).bps) for the No-Intro dump `Isigarki (World) (WonderWitch) (Program) (Unl).wsc`

How to apply it, what is translated and the known issues: [WonderWitch patches](../../patches/README.md).

## Download from Qute (original archive)

- [isigarki.lzh](http://wwgp.qute.co.jp/2003/entries/entries/00006/isigarki.lzh) — Original package · 203.2 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| isigarki.lzh | `f50277ce227cba4265f271a1c97ebdd163f05b8ad253105d45db4b64f469bfbc` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2003/entries/index.html)
- [Collection ZIP · 2003 · All entries](http://wwgp.qute.co.jp/2003/entries/wwgp2003entry.zip)

## English reading copies

- [files/readme.htm](#files-readme-htm)

<a id="files-readme-htm"></a>

### files/readme.htm

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

- ISIGARKI - Operations  
Isigarki Operation Manual (C) Genjiro Iikawa 2003  
Isigarki Ver 1.00  
2003/04/11  
(FreyaOS 1.2.0)  
Isigarki is a GPS tool for GARMIN, which is dedicated to WonderSwan Color+WonderWitch and WonderWitch Player.  
However, if you use it as a data logger without looking at the map, WonderSwan will also work.  
Not only climbing, but also walking on unfamiliar land such as travel, lightweight and long lasting and convenient.  
\[Requirements\]  
\<Hardware\>  
· WonderSwan Color (Cr crystal is preferable)  
· WonderWitch or WonderWitch Player (communication cables are also important)  
· GARMIN mobile GPS (tested by eTrex mini)  
and, PC connection cable (no matter genuine)  
· PC (RS232C terminal required, suitable for models with 128M or more memory)  
\<Software\>  
· stone wall (Isigarki.fx, arrow.fr)  
· Ishigiki converter (Isi.exe) \[Isiconv.exe\]  
WonderWitch  
· Kashmir 3D (tested with ver7.50, required local electronic map information)  
and, Auto Cutters · Plugins  
· Natural color conversion tool (by colorcnv.exe N.H.)  
· Paint, BMP image size can be changed  
\[How to use\]  
\<Map preparation\>  
Note: Save and read all in the same folder.  
1. From Kashmir 3D, with Auto Cutter Plug-in  
Cut out the map you want.  
The above cutter should be saved in GarmapCE format, BMP format, and 8 bits of color.  
It may be convenient to set the waypoint etc. in the place that is marked.  
Note) On the lower right, cut out a little larger.  
In addition, BMP size can only be converted to 600 pixels vertically or 600 pixels horizontally without regard to zoom/shock.  
(Also available in 800, 400, etc.)  
The map is not compatible with the large or small maps.  
2. Paint, etc., cut 0.bmp file width and height  
Based on the top left, transform to eight multiples.  
3. Launch the natural color conversion tool (colorcnv), open 0.bmp, and when decoloring  
Set the color reduction-color scheme to set the number of pallets to 15.  
Other colors are reduced by default.  
After the conversion, select the 16 color pack mode with the save of the resource format  
Save.  
4. Launch Ishigiki Converter (Isi) and press File Select button. Select 0.fr and click  
Press the Start button.  
Convert coordinate values from Tokyo to WGS84(ddd.dddddd°), but if you are subtle, please fix it.  
ISICONV0  
ISICONV1  
5.When you start, ISIM, ISIM and ISIMAPB1~B4.fr can be done almost instantly. \[ISIMAPA.fr\]  
s s o s t o o t s u o r o y o u t u  
\<I try to use it in real time\>  
1.TransMagic, etc., isigarki.fx and arrow.fr, ISIM.fr and ISIMAPB1~B4.fr are all \[ISIMAPA.fr\]  
Copy to /rom/side of WonderWitch.  
2.Connect the GPS communication cable and the WonderWitch cable.  
3. Put the GPS value, and set the I/O format to "GARMIN".  
4. After receiving the GPS satellite, turn on WonderSwan.  
5. Launch WonderSwan's "ISIGARKI" and check whether "GPS connection test" can be done correctly.  
6. Press "MAP DISP.V", save track log and then show current position (red arrow flashes).  
ISIGARKI1  
X1~ X4 button : scrolling map  
Y1~ Y4 button : Back to current position  
B button : Back to menu  
If the current location and map location are swelling,  
You can adjust the button by holding the button.  
(However, if you close the stone wall or turn off the power, you will return to the original coordinate)  
Note: The coordinates in the GPS are not always acquired, so  
If you do not move, it seems that you do not get the coordinates.  
(In case of Pokénavi mini)  
If you want to get it right away, clear the track memory in the GPS or move it.  
\<Other menu\>  
· Track reception ← GPS: Save track log from GPS.  
· Track reception ← GPS (interval): Keep track log regularly from GPS.  
· Track transmission → PC: Save track log on your PC.  
· Config: Change the setting value.  
\[Additional notes\]  
"absolute value" of the Ishigiki converter is a mode that gives the coordinate value of the map with the value of the GPS inside.  
Don’t worry because it’s biological.  
Also, Kashmir 3D (Cash 7.50) is not supported by Pokenabi,  
It seems that there is no problem even if the truck log is handled as eTrex English version.  
GPS characteristics, in areas where the buildings are dwelling,  
I think that only the inaccurate result can be expected.  
\[Acknowledgments\]  
This software, Hiroaki NAKAMURA, produced by gigo  
"GPS TOOL for WanderSwan"(gar2wsg), added features are formed.  
Thank you for your understanding.  
The natural color conversion tool is followed by the previous work, and it is a suspicious N.H.  
Of course, Kashmir 3D author, Mr. Tomohiko SUGIMOTO  
WonderWitch Qute & Bandai Developers  
GARMIN and US military power (meaning the Iraq War!),  
I gave me a lot of energy, I was very grateful to the beautiful sea and mountains of Ishigari Island and the beautiful sea of Saito Island!  
\[Copyright\]  
Basically, it is possible to change freely.  
If you want to fix it, please do bang(^\_^;  
However, we do not take responsibility for damage caused by installing or playing.  
Please understand beforehand.  
\[Contact\]  
Genjiro Iikawa  
Mailto: blue\_sugar\_ss@yahoo.co.jp  
If you have any questions, please contact us.

---

[← WWGP catalogue](../README.md)
