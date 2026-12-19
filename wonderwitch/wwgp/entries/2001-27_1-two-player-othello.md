# Two-Player Othello

**WonderWitch Grand Prix 2001, entry No. 27.1**

Katsuhiro Shishido

> Play Othello against another person over a communication link. Companion development tools have separate catalogue numbers.

*Open · 1 FX*


## English patch

![Taisen Othello Game, English patch](img/Taisen-Othello-Game-World-Ja-WonderWitch-Unl.png)

- [Taisen Othello Game (WonderWitch) (EN v0.9).bps](../../patches/Taisen%20Othello%20Game%20(WonderWitch)%20(EN%20v0.9).bps) for the No-Intro dump `Taisen Othello Game (World) (Ja) (WonderWitch) (Unl).ws`

![Taisen Othello Game, English patch](img/Taisen-Othello-Game-World-Ja-WonderWitch-Unl.png)

- [Taisen Othello Game (WonderWitch) (EN v0.9).bps](../../patches/Taisen%20Othello%20Game%20(WonderWitch)%20(EN%20v0.9).bps) for the No-Intro dump `Taisen Othello Game (World) (Ja) (WonderWitch) (Unl).ws`

How to apply it, what is translated and the known issues: [WonderWitch patches](../../patches/README.md).

## Download from Qute (original archive)

- [othello.EXE](http://wwgp.qute.co.jp/2001/entry/00027.1/othello.EXE) — Self-extracting EXE · 34.0 KiB

### Individual WonderWitch files (1)

A single FX file may need other resources. The original package keeps the files together.

- [othello/othello.fx](http://wwgp.qute.co.jp/2001/entry/00027.1/othello/othello.fx) — FX · 10.6 KiB

### More from Qute (1)

- [othello/readme.txt](http://wwgp.qute.co.jp/2001/entry/00027.1/othello/readme.txt) — Original document · 4.0 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| othello.EXE | `53c8763a809bd0bb293947a29fd3cf716378e8da6ac65c9be546b7553440f5ac` |
| othello.fx | `085a34674e484f3f7e2cb9797c79daac156c1503c71a7eeab74a2f407df2949f` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part A](http://wwgp.qute.co.jp/2001/entry2001a.zip)

## English reading copies

- [othello/readme.txt](#othello-readme-txt)

<a id="othello-readme-txt"></a>

### othello/readme.txt

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00027.1/othello/readme.txt) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Two-Player Othello  /  readme.txt  
English reference translation  /  WWGP 2001-27.1

\<Title\>  
Two-Player Othello

\<Contents\>  
Two-player jack game with communication cable  
It is not easy to think about the algorithm of ointment, to the game  
I'm not. I'm just a hand-cut.  
The ozone part was about two weeks, but it took three weeks for the communication part.  
I got. It might be better to think of the algorithm of Owen.  
,, ', },.,?,!, :, \], ; } }. } '.. ' } }}, y.? }?  
WonderSwan is a game that is just like playing the game.  
No, I don’t.

\<System requirements\>  
Connect two WonderSwan with a communication cable.  
&nbsp;OS:V1.03(V1.10)

\<Controls\>  
Connect two WonderSwan with a communication cable and run program  
. The program takes asynchronous when it is executed. Until it is connected  
It becomes a standby state.  
When the communication is established, move to the pre-government/go-gover. The pre-ghost is black and the back attack is white  
. If you enter one of the most common, the other is the same  
I will, I will decide the attack after the attack by talking, and then I can enter one  
it seems  .  
After that, it is a normal game. There is no place to go and the path is generated  
Press A to move the order to the opponent.  
lay stones in all locations, or games if both sides are gone  
End. The exit judgment appears, or the input state of whether to continue the game  
will. If one enters in this case, the other is the form according to it  
'A: From the beginning', you can re-enter the attack after the attack.  
Start, select “B: End” to finish two programs simultaneously  
shimasu  .  
Press the “START” button to finish the game.  
END? Then, press A button. (B)  
(Send and cancel) Message of interrupt request is issued on the screen of the opponent  
'A:Yes' program is finished, and 'B:Cancellation' is pressed.  
and, on this screen "rejected. ”It appears, the game is  
Continue as it is. (However, if you press the START button twice, force  
END) Press START button to make the interrupt request mode  
Whenever, the game will end when the interrupt request from the opponent comes.

\<Technical notes\>  
RS232C received part was interrupted.  
I wanted to use a fixed-cycle interrupt (VBLANK), but I would like to do it well  
I didn’t. I didn’ts test separately but I didn’  
set interrupts, not going well. Simultaneously two interrupts  
Do you have to set up? Or, what is wrong setting  
? I realized in another way because I can not do it.  
There is a buffer for the above program, so there is a lot of  
data is received, and the buffer used in the program  
When the received data is over the end of the buffer and at the beginning of the buffer  
to identify, flag (named bounds in this program)  
I'm not required by WS, so I'm ready  
but not used.  
I thought I would be able to deal with NAK responses to initial data, but,  
must be, quite a lot. Can not check the reception  
If there is an error, do not send NAK, re-by timeout all  
I decided to deal with it by sending. I think that I should be doing so 1/3  
I've lost it.  
The connector can be considered as when the communication is disconnected during the game  
err, program crashed, WS cut off, (progra  
There was a bug in the um) etc. If the connector is out, it is a problem if you connect immediately  
If you have any other problem, the game itself is not able to continue,  
I don't care about the communication. If an abnormality occurs,  
I think I can only do it from the beginning because I get out. It seems cold.  
(I'm sorry)  
VC++ has created a communication test program  
However, the way of sending and receiving is almost the same.

The debugger-free program was so hard, and the debug  
I realized that the buga is the thing that was.  
The editor uses the visual studio editor.  
The most familiar thing. Empty project as a console app  
Create, use only the editor part. Functions in the class view  
The list is displayed, so it is quite convenient because it can fly to each function from there.  
With DOS windows to the tool in the Al-studio menu, register the transfer tool  
I just started to make the kimmake from DOS window.  
You can also start the transfer tool from there.

\<I\>  
Katsuhiro Shishido  
Lives in Tamiko-cho, Tobetsu-cho, Ishikari-gun, Hokkaido  
Graduated from Department of Mechanical Engineering, Hokkaido Institute of Technology (Hydraulic Dynamics Laboratory)  
Computers are not to be a friend of this 23 years.

---

[← WWGP catalogue](../README.md)
