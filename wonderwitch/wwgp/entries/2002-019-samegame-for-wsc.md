# SameGame for WSC

**WonderWitch Grand Prix 2002, entry No. 19**

KP (Keisuke Nomura) · Puzzle

> Clear groups of matching tiles in this WonderSwan Color adaptation of SameGame. Y3 starts a new round.

*Games · 2 FX · 2 FR*


## English patch

![Samegame for WSC, English patch](img/Samegame-for-WSC-World-WonderWitch-Unl.png)

- [Samegame for WSC (WonderWitch) (EN v0.9).bps](../../patches/Samegame%20for%20WSC%20(WonderWitch)%20(EN%20v0.9).bps) for the No-Intro dump `Samegame for WSC (World) (WonderWitch) (Unl).wsc`

How to apply it, what is translated and the known issues: [WonderWitch patches](../../patches/README.md).

## Download from Qute (original archive)

- [piece.lzh](http://wwgp.qute.co.jp/2002/entry/00019/piece.lzh) — Original package · 27.3 KiB

### Individual WonderWitch files (4)

A single FX file may need other resources. The original package keeps the files together.

- [piece/piece.fr](http://wwgp.qute.co.jp/2002/entry/00019/piece/piece.fr) — Resource · 1.5 KiB
- [piece/same.fx](http://wwgp.qute.co.jp/2002/entry/00019/piece/same.fx) — FX · 14.7 KiB
- [piece/sample.fr](http://wwgp.qute.co.jp/2002/entry/00019/piece/sample.fr) — Resource · 1.5 KiB
- [piece/sample.fx](http://wwgp.qute.co.jp/2002/entry/00019/piece/sample.fx) — FX · 1.7 KiB

### More from Qute (1)

- [piece/readme.htm](http://wwgp.qute.co.jp/2002/entry/00019/piece/readme.htm) — Original document · 1.7 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| piece.lzh | `88f8a7bcc3c69103699ddd2f21688a15e449593c29ae58df84753dc92912bfce` |
| piece.fr | `93c4579f8b2553efb8419a904fd596ae7e0b1e2b70d919928fecc1ef92723e4e` |
| same.fx | `aeefc544a0f4d9c8edbcc063ce6329868a3725023e2e0b03931fec4f7e97bb58` |
| sample.fr | `5823651a8e2341af5f8320a31ad8397159d9639ea93e2aa276ff2779f900a0fc` |
| sample.fx | `46f5d8a6db2c3052a80144b5ab50a8c8ffd28ef1601e63720e68e62efd3832d3` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2002/allworks.htm)
- [Collection ZIP · 2002 · Games](http://wwgp.qute.co.jp/2002/entry/wwgp2002_game_entry.zip)

## English reading copies

- [piece/readme.htm](#piece-readme-htm)
- [piece/piece.htm](#piece-piece-htm)

<a id="piece-readme-htm"></a>

### piece/readme.htm

[Original on Qute](http://wwgp.qute.co.jp/2002/entry/00019/piece/readme.htm) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

Description  
· Title  
SameGame for WSC  
· Genre  
Puzzle  
· About the author  
Name:KP(Keisuke Nomura)  
Copyright © KNOMURA All Rights Reserved. \[knomura@k6.dion.ne.jp\]  
MonthlyMho  
· How to use  
The rule is similar to the usual slight. You can turn off if two or more consecutives up and down.  
X button to move left and right, and select it with A button. Press B to cancel the previous operation.  
You can start a new game with the Y3 button. You can immediately ending the game with the START button.  
\[Loading Koma data\]  
In "Same for WSC", you can use the koma data you created.  
Please refer to this page for how to create koma data. As a sample, please transfer sample.fx to /rom0.  
Press X4 to, read the koma data. Select the komas data on the left and right, and decide it in A.  
· System requirements  
"Sumegame for WSC" supports WonderSwan and WonderSwan Color.  
· Concept  
WonderSwan and WonderSwan Color are the concept of this project.  
· Highlights  
I can see the character in color mode. Yes.  
· Technical notes  
naidesu  .

<a id="piece-piece-htm"></a>

### piece/piece.htm

*Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

How to make Koma data  
This section explains how to create koma data for "Same for WSC".  
1.To paint a picture.  
Please write the picture of the picture below. The size of the saddle is 16x16. The size of the whole is 96x32. The second step is the picture when you select, but it is not used under the background of the left edge. Although you need to save as a 16-color bitmap, the palette 0 color will turn white. It is better to use the software that can assign the pallet.  
2. Convert pictures.  
bmpcnv converts to resource file. Use -m0 as an option.  
3. Further convert.  
Convert mkfent to WonderWitch format.  
4. Transfer.  
Please make sure to transfer to rom0/.

---

[← WWGP catalogue](../README.md)
