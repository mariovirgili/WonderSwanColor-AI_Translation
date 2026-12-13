# Getting Drunk for WonderWitch

**WonderWitch Grand Prix 2001, entry No. 79**

Yoshiyuki Nakano

> Travel through successive stages and aim for a high score in this deliberately unsteady game.

*Open · 1 FX*

## Download from Qute (original archive)

- [yoppa.zip](http://wwgp.qute.co.jp/2001/entry/00079/yoppa.zip) — Original package · 72.5 KiB

### Individual WonderWitch files (1)

A single FX file may need other resources. The original package keeps the files together.

- [yoppa/yoppa.fx](http://wwgp.qute.co.jp/2001/entry/00079/yoppa/yoppa.fx) — FX · 27.1 KiB

### More from Qute (1)

- [yoppa/README.txt](http://wwgp.qute.co.jp/2001/entry/00079/yoppa/README.txt) — Original document · 4.3 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| yoppa.zip | `857d2b9dbef3ffebccbeef9981e2539c0704aa6b8da60f6ba4e3c7d02494eec4` |
| yoppa.fx | `ceffd0e3df805a5daae79f9d818317c67b5c87eed4319dbd36da34cc5974c9ce` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part B](http://wwgp.qute.co.jp/2001/entry2001b.zip)

## English reading copies

- [yoppa/README.txt](#yoppa-readme-txt)
- [yoppa/yoppa\_src/LICENSE.TXT](#yoppa-yoppa-src-license-txt)

<a id="yoppa-readme-txt"></a>

### yoppa/README.txt

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00079/yoppa/README.txt) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Getting Drunk for WonderWitch  /  README.txt  
English reference translation  /  WWGP 2001-79

"Drunk Game for WonderWitch" Instructions for WWGP

2001/08/31 NAKANO Kiyuki(Yes/No Software)  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Web:   http://yns.rlki.nu/  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;WebWW: http://yns.rlki.nu/develop/wwitch/  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Mail:  yns@rlki.nu

1. Introduction

"I'm a game that is good for Pico Pico Games!"  
This is a portable drunk game made by Poquecon.

2. Philip

Meat you are trying to drink sake today.  
But you should not go to a shop where you drink alcohol.  
It today's meat you're already drunk. Well, this was always that.  
So, can you make meats at the shop?  
That’s right, the goal of meat-kun is to skeen 99 restaurants.

3. System requirements

Model: Wonders One / WonderSwan Color  
OS version: FreyaOS 1.0.0 or higher

4. How to use and how to operate

(1) Installation

Transfer the included 'yoppa.fx' to WonderWitch cartridge.

(2) Purpose of the Game

steering the flicker, passing through the gap of the wall that is pulling from the front,  
Please proceed to the end of the stage.  
To be as far as possible, it is the purpose of this game to win many points.

Simple operation description:  
A: Game Start (Title), Accelerate to the Upper (Game)  
B: Replay (Title)  
START: Game interruption (no pose)

(3) Controls

\[Title screen\]  
The menu will appear on the top right.  
The game starts with the 'A' button.

Menu:  
Frequently asked questions:  
Start normal game in clear format.  
Challenge Limits:  
Score Attack mode. Play specific faces and compete for the number of points.  
Select the face and start with the 'A' button.

'B' button on the title screen and the last cleared stage replay  
Play.

Press ‘START’ to finish this game.

\[Game\]  
The small character in the center of the right is "Meat-kun".  
The game begins when the counted Dan ends.

'A' button and move up. Other keys don't use.  
'A' button is released and you will fall down.

Moves are well adjusted because inertials work, and the wall and upper and lower  
Please proceed to the ground.  
It is a stage clear when you reach the left end of the screen to a certain extent.

The game can be interrupted at any time by hitting 'START'.

(4) Score

This game is "to go to the next stage" and "to choose many points"  
The main purpose is to play "to avoid pointing as much as possible"  
You can go to the stage before you go to the wall or ground, but to choose the highest score  
You need some techniques.  
This is a series of points.

· Move  
You can get points just by moving.  
The larger the number of points you’re going to see.  
· Spark  
The flicker is “Kiku-kun” and “Kimono” are scattered up and down.  
While this flower is coming, the number of 16 times of "moving" is included, when aiming for high score  
Proactively go to the bald and will be good.  
· Fence  
If you hit the upper and lower "rail", you will get a point of "the number of stage x 256" which is broken.  
Let’s go to break positively when the gap between the wall is near the ground.

The number of points will be larger every time the stage progresses, but the number of points that “Flowers” and “rails” will be increased.  
You can open a lot of points (double to several times),  
When aiming for high score, you will need to actively aim for the above two.  
Also, of course, in the score attack mode, the most important point of “Flowers” and “rails”  
youso tonarimasu  .

(5) Stage configuration

The gap between the wall is narrowed when the stage progresses.  
The gap becomes wider when it comes to a certain stage, and the speed that goes on instead of  
Inertial (speed up and down) becomes faster.

The speed is faster than normal humans can not clear on the stage of the previous  
but, because it is really a stage that cannot be cleared by humans,  
Please check the list of the items.

5. Development concept

The old-fashioned "sick-out game" transplant.  
This concept is written in WonderWitch's box  
Create - Picopico Game Transplant  
I received.

6. Highlights

"Trying" elements are put into the game of "smoky" drunk game  
Increased. Also, the visual effects are introduced into the “now” game  
geteimasu  .

7. Compile source code

LSI-C86  
\> kmmake  
executable file is created.  
Please transfer the finished 'yoppa.fx' to WonderWitch.  
If GAE's wwputw is on PATH,  
\> kmmake install  
You can transfer the executable file.

8. Changes and Distribution

source code can be changed or re-published in the form of BSD style license.  
The executable file should be distributed in the following form of LSI C-86 for WonderWitch license.

<a id="yoppa-yoppa-src-license-txt"></a>

### yoppa/yoppa\_src/LICENSE.TXT

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Getting Drunk for WonderWitch  /  LICENSE.TXT  
English reference translation  /  WWGP 2001-79

Getting Drunk for WonderWitch

License

&nbsp;Copyright (c) 2000, 2001  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Yes/No Software (Yoshiyuki Nakano). All rights reserved.

&nbsp;Redistribution and use in source and binary forms, with or without  
&nbsp;modification, are permitted provided that the following conditions  
&nbsp;are met:  
&nbsp;1. Redistributions of source code must retain the above copyright  
&nbsp;&nbsp;&nbsp;&nbsp;notice, this list of conditions and the following disclaimer.  
&nbsp;2. Redistributions in binary form must reproduce the above copyright  
&nbsp;&nbsp;&nbsp;&nbsp;notice, this list of conditions and the following disclaimer in the  
&nbsp;&nbsp;&nbsp;&nbsp;documentation and/or other materials provided with the distribution.

&nbsp;THIS SOFTWARE IS PROVIDED BY THE REGENTS AND CONTRIBUTORS \`\`AS IS'' AND  
&nbsp;ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE  
&nbsp;IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE  
&nbsp;ARE DISCLAIMED.  IN NO EVENT SHALL THE REGENTS OR CONTRIBUTORS BE LIABLE  
&nbsp;FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL  
&nbsp;DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS  
&nbsp;OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION)  
&nbsp;HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT  
&nbsp;LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY  
&nbsp;OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF  
&nbsp;SUCH DAMAGE.

---

[← WWGP catalogue](../README.md)
