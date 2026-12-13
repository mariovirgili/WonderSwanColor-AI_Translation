# Rainbow Ballistic Missiles

**WonderWitch Grand Prix 2003, entry No. 31**

NAGTOSHOP · Shooter

> A colorful shooter entered in the games division of the 2003 competition.

*Games · WonderSwan Color · 1 FX*

## Download from Qute (original archive)

- [niji.lzh](http://wwgp.qute.co.jp/2003/entries/entries/00031/niji.lzh) — Original package · 46.9 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| niji.lzh | `1817fd865a34a20f0b023259fd7ebc1906208cb8ce37e718b99b5854dd67d0dd` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2003/entries/index.html)
- [Collection ZIP · 2003 · All entries](http://wwgp.qute.co.jp/2003/entries/wwgp2003entry.zip)

## English reading copies

- [niji/readme.txt](#niji-readme-txt)

<a id="niji-readme-txt"></a>

### niji/readme.txt

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Rainbow Ballistic Missiles  /  readme.txt  
English reference translation  /  WWGP 2003-31

Title :Nigiro Ballistic  
Entry : Shooting game  
About the author:  
Name : Toshiyuki Nagata (Nagata · Toshiyuki)  
Copyright © 2019 js4.so-net.ne.jp \[nagtos@js4.so-net.ne.jp\]  
Website :http://www005.upp.so-net.ne.jp/nagtos/

OVERVIEW:  
Keep the territory protected within the time limit as you shoot down the pineapple that falls from above.

Setup:  
Please prepare sound.il in the program area.  
transfer niji.fx to the program area.  
Then, select "Nigiro Ballistic" in the Lancia.

Caution:  
Even if any failure occurs by this software,  
We are not responsible for any damages. Please use the product after the use.  
If you run this software for the first time,  
Create a file niji.dat("Bancho Record") in the work area.  
This is a data file that remembers the final reach and the scores at that time.

How to play:  
I dropped the river from above to the lower territory (mountain and building group)  
Keep Shooting.  
There is a limit time (TIME) in the upper right part of the screen, and the stage is clear when the limit time is 0.

The bonus points will be entered in the order of shooting and dropping the uterus.  
3 consecutive shots of the same color and shots of same color,  
Shooting the pineapple in the order of the top of the screen will be a rainbow.  
If the same color shot and the rainbow are generated continuously  
Bonus score magnification increases (maximum 8 times).  
Refer to the following "How to add points" for the calculation method of bonus score.

Each 100,000 points are added to the score will be considered one residue.

If the left is hit by the self-moving gun, the remaining machine (displayed at the top right of the screen) is lost.  
Game over when the machine hits the left side with 0.  
If you hit the territory, you will be game over immediately even if you have a residue.

10 faces. Go to the high score.

Controls:  
Title screen: \[Y2\]\[Y4\] cursor move  
X3 — Confirm  
\[START\] program end

score high Back to the title screen  
\[START\] program end

In the game: \[Y1\] Move your own plane to the left  
\[Y3\] Move your own machine to the right  
\[X3\]Firing bullets  
START — Pause  
\[X2\] pose end  
\[X4\] program end

How to add points:  
Beginners’ Score:  
Red: 40 points  
Orange: 50  
Yellow: 60 points  
Yellow Green: 70 points  
Green: 80 points  
Blue: 90 dots  
Purple: 100 points

How to calculate the same color shot:  
(Score of the sampling unit) × (coordinary number)

How to calculate the rainbow:  
(Total score of sampling unit) × (Number of sacks) × (Council number)

If the remaining device is left when the game is cleared, 10,000 points will be added per remaining device.

High score tips:  
Number of consecutive times  
Rainbow Shooting→Rainbow Shooting →Rainbo...  
Like, it is retained even if you shoot another way on the way,  
If you have accidentally shot red to another color,  
The treatment of the same color shot and holding the continuous number of times is taken.

Also, you can save the number of consecutive shots,  
There is also a means of doing a rainbow if you become a scene that can be shot.

Because the rainbow is higher than the same color shot,  
than earning a kotsuk bonus score in the same color shot,  
It is better to get a sleek bonus score with a rainbow.

System requirements:  
This product is only compatible with WonderSwan Color.  
Wonders Crital unchecked. Perhaps it will be fine.  
Checking the operation in OS version 1.2.0.

Highlights:  
It was not to let anyone to game development by shooting and defeating the enemy.  
If you have a residue, you will be game over immediately.  
There is a feeling of tension of one-in-one death.  
Two types of pineapple chains are available,  
I have a wider range of games.

Also, various functions in the commercial game (pose, title, score ranking,  
Stage start · End stage) implemented.

Technical notes:  
Shooting game hash algorithm and data structure  
"WonderSwan Game Programming" and  
"Game programming recipe" has been modified.

Title screen rainbow part scroll screen 1,  
The part that you want to show the rainbow is set to the transparent color in screen 2.

score high The rainbow pattern of the ranking is,  
Characters are rewritten every pattern changes.

game over the direction when the dinosaur falls on the territory,  
All pallets are made by changing from white to black.  
No change in the LCD color map.

Attachment configuration:  
Image C format files:  
ball.h Ball  
battery.h Player  
logo.h Title Logo  
machi.h Mountains, Buildings  
mark.h Shop  
missile.h Missile  
night.h Background  
shikaku.h 8x8 Fill  
tama.h Bullets and others

niji.c Source files  
niji.cf Reference file for mkfent  
pittari.fx Bullet Body  
readme.txt Read the document now

aaa.bmp Snapshot: Name entry  
ball.bmp Image: Ball  
battery.bmp Image: Self-Mobility  
clear.bmp Snapshot: Stage Clear  
logo.bmp Image: Title Logo  
machi.bmp Image:Territory (Mountain, Buildings)  
mark.bmp Image: Shop Chapter  
miss.bmp Snapshot: Your own machine hits your skin  
missile.bmp Image: sq.m.  
night.bmp Image: Background  
play.bmp Snapshot: On stage  
ranking.bmp Snapshot: High score Ranking  
shikaku.bmp Image:8x8 Fill  
start.bmp Snapshot: Start Stage  
tama.bmp Image: bullets and others  
title.bmp Snapshot: Title screen

format Reference file for bmpcnv  
makefile See file when running the kmmake command

References:  
WonderSwan Game Programming  
Hitoshi Naga, Softbank Publishing, 2001  
shooting game hash algorithm and data structure,  
Fixed function to make characters when the body is vertical.  
Revised Edition 2 Game programming Recipes algorithm and data structure  
arima moto tsuyoshi cho,SoftBank Publicing,2001  
Shooting game has been modified with hash algorithm and data structure.

Production · Work:  
NAGTOSHOP is the software of NAGTO SHOP.  
However, distribution, modification, copying etc. can be done freely.  
This software is freeware.

(c)2003 NAGTOSHOP

---

[← WWGP catalogue](../README.md)
