# WonderSwan Software Development Tools

**WonderWitch Grand Prix 2001, entry No. 40**

Kenichiro Igeta

> A desktop development aid for WonderSwan programmers. The package is named WWCTool.

*Open · 5 FX*

## Download from Qute (original archive)

- [WWCToolA.lzh](http://wwgp.qute.co.jp/2001/entry/00040/WWCToolA.lzh) — Original package · 562.1 KiB

### Individual WonderWitch files (5)

A single FX file may need other resources. The original package keeps the files together.

- [WWCToolA/WWCTool/BmpView/BmpView.fx](http://wwgp.qute.co.jp/2001/entry/00040/WWCToolA/WWCTool/BmpView/BmpView.fx) — FX · 10.3 KiB
- [WWCToolA/WWCTool/Hello/Hello.fx](http://wwgp.qute.co.jp/2001/entry/00040/WWCToolA/WWCTool/Hello/Hello.fx) — FX · 6.0 KiB
- [WWCToolA/WWCTool/Roll/Roll.fx](http://wwgp.qute.co.jp/2001/entry/00040/WWCToolA/WWCTool/Roll/Roll.fx) — FX · 9.9 KiB
- [WWCToolA/WWCTool/Roll2/Roll.fx](http://wwgp.qute.co.jp/2001/entry/00040/WWCToolA/WWCTool/Roll2/Roll.fx) — FX · 9.8 KiB
- [WWCToolA/WWCTool/TextView/TextView.fx](http://wwgp.qute.co.jp/2001/entry/00040/WWCToolA/WWCTool/TextView/TextView.fx) — FX · 9.4 KiB

### More from Qute (1)

- [WWCToolA/WWCTool/README.htm](http://wwgp.qute.co.jp/2001/entry/00040/WWCToolA/WWCTool/README.htm) — Original document · 36.1 KiB

### File checksums

SHA-256 of the downloads checked on 13 December 2026.

| File | SHA-256 |
| --- | --- |
| WWCToolA.lzh | `1391a6abec30d6a9dbe17f5940d5f12c69196966d28f321e87a7121914e88e7a` |
| BmpView.fx | `47327a18826a8ddbb236d068db92c3bdc8c14c813e82366e6a530c58662c8b59` |
| Hello.fx | `67b6a60df61c513777c9f78f2bcee601c7887b1e405ba5a6346dfc0f80881d5e` |
| Roll.fx | `07edf8b2fa364a9ed981c85a153980afe12a0e51dc91ece996237e2735182c12` |
| Roll.fx | `9be3c6ec7c7e007ead5e8528ad0fbc38739e995d74ad00b011d492576c5bc216` |
| TextView.fx | `aa00cb2778d35edf0d27b6b9ed1c6b4916808fdf7ed8a97ab295942aae220f58` |

## Qute

- [Qute catalogue](http://wwgp.qute.co.jp/2001/allworks.htm)
- [Collection ZIP · 2001 · Part A](http://wwgp.qute.co.jp/2001/entry2001a.zip)

## English reading copies

- [WWCToolA/WWCTool/README.htm](#wwctoola-wwctool-readme-htm)

<a id="wwctoola-wwctool-readme-htm"></a>

### WWCToolA/WWCTool/README.htm

[Original on Qute](http://wwgp.qute.co.jp/2001/entry/00040/WWCToolA/WWCTool/README.htm) · *Unofficial English reading copy. Some wording was machine-translated. The original author retains the rights to this text.*

WonderSwan Software Development Auxiliary Tool  
2001/1/25 Kenichiro Iji  
Title  
WonderSwan Software Development Auxiliary Tool  
About the author  
Kenichiro Igeta  
How to use  
Unzip WWCTool.lzh.  
Launch WWCTool.exe.  
Create a program.  
System requirements  
WWCTool.exe  
PC after penta  
WWCTool.exe  
WonderSwan Color only  
Version  
2.0  
Other information  
Development environment  
850MHz, 256MByte, WinMe  
C++Builder Ver5.0  
Environment confirmed  
Penta 3 800MHz, 768MByte, Win98  
Hitachi Flora, Celeron?MHz, 128MByte, Win95  
Concept  
A tool that anyone can easily develop WonderSwan Color program.  
Highlights  
The WWCmain.lib absorbs the difference between vertical position and horizontal position.  
Event-driven program.  
Technical notes  
Lastly, I will explain.  
Development Tutorial  
Hello World  
1. First  
Create a folder called Hello. (To save the source of the program developed)  
Launch WWCTool.exe and select Create New File Menu.  
Save it in Hello.c to the Hello folder earlier because the save dialog is popped up.  
2. Setting up the form  
Select the Form tab in the left panel.  
Enter true in the StartClose command line input field.  
In the formColor command line input field (BLUE \< \< 4) \_ Enter BLUE.  
Double-click the OnCreate command line input field of Form. (EFormCreate will enter automatically)  
Double-click again to avoid editing screen  
Move to EFormCreate(void), so the part of bold  
void EFormCreate(void)  
{  
ImagePuts(Image1, 1, 1, "Hello,  
World!", WHITE, BLACK);  
}  
Enter as above.  
3. Setting Images  
Select the Image tab on the left panel.  
Image1  
OnKeyUp  
Upper left coordinate 1 1  
Height 15 5  
Image ImageBuf1  
Image width height 15 5  
Enabled true  
Enter as above.  
To the global variable of the edit screen  
UCHAR ImageBuf1\[15\*5\*32\];  
Enter as above.  
The relationship between the image buffer and the area displayed in the screen tab is cleared.  
4.Finish  
Save the file over and press the Compile button.  
Transfer to WonderSwan and execute it.  
Hello, World!  
If the start value is finished, it will be displayed.  
Roll  
1. First  
Create a folder called Roll. (To save the source of the program developed)  
Launch WWCTool.exe and select Create New File Menu.  
Since the save dialog appears, save it in Roll.c to the previous Roll folder.  
2. Setting up the form  
Select the Form tab in the left panel.  
Enter true in the StartClose command line input field.  
In the formColor command line input field (BLUE \< \< 4) \_ Enter BLUE.  
Double-click the OnCreate command line input field of Form. (EFormCreate will enter automatically)  
Double-click again to avoid editing screen  
Move to EFormCreate(void), so the part of bold  
void EFormCreate(void)  
{  
ImagePuts(Image1, 0, 0, "sample of rolls",  
WHITE, BLACK);  
ImagePuts(Image1, 0, 1, "Triple buffer use?",  
WHITE, BLACK);  
ImagePuts(Image1, 0, 2, "When the horizontal display mode",  
WHITE, BLACK);  
ImagePuts(Image1, 0, 3, " A button to display vertically",  
WHITE, BLACK);  
ImagePuts(Image1, 0, 4, " Display area change with B button",  
WHITE, BLACK);  
ImagePuts(Image1, 0, 5, " Roll with X button",  
WHITE, BLACK);  
ImagePuts(Image1, 0, 6, "When in vertical display mode",  
WHITE, BLACK);  
ImagePuts(Image1, 0, 7, "X3 button to display horizontally",  
WHITE, BLACK);  
ImagePuts(Image1, 0, 8, "Change the display area with X4 button",  
WHITE, BLACK);  
ImagePuts(Image1, 0, 9, " Roll with Y button",  
WHITE, BLACK);  
chdir("/rom0/");  
ImageLoadFromFile(Image1,  
"Map.bmp");  
Form-\>Focused = 1;  
}  
Enter as above.  
3. Setting Images  
Select the Image tab on the left panel.  
Double-click the image1 on the OnKeyUp command line input field. (EImage1KeyUp will be automatically entered)  
Image1  
OnKeyUp EImage1KeyUp  
Upper left coordinate 1 1  
Height 12 12  
Image ImageBuf1  
Image width height 32 32  
Enabled true  
Enter as above.  
To the global variable of the edit screen  
UCHAR ImageBuf1\[32\*32\*32\];  
Enter as above.  
Double-click the image0 on the OnKeyUp command line input field.  
void EImage1KeyUp(UINT Keys)  
{  
static int Mode=0;  
if(Keys & Key-\>Enter){  
FormViewChange(!Form-\>TateView);  
ImageTateYoko(Image1);  
}  
if(Keys & Key-\>Esc){  
if(Mode == 0){  
Image1-\>Width = 20;  
Image1-\>Height = 16;  
Mode=1;  
}else{  
Image1-\>Width = 12;  
Image1-\>Height = 12;  
Mode=0;  
}  
}  
}  
Enter as above.  
3. Timer setting  
Select the Timer tab on the left panel.  
Double-click the timer on the OnTimer command line input field. (ETimerTimer will enter automatically)  
Interval 200;  
Enabled true;  
Enter as above.  
Double-click the timer onKeyUp command line input field.  
void ETimerTimer(void)  
{  
if(Form-\>Key &  
Key-\>Right){  
Image1-\>ImageLeft++;  
}  
if(Form-\>Key & Key-\>Left){  
Image1-\>ImageLeft--;  
}  
if(Form-\>Key & Key-\>Up){  
Image1-\>ImageTop--;  
}  
if(Form-\>Key & Key-\>Down){  
Image1-\>ImageTop++;  
}  
}  
Enter as above.  
4.Finish  
Copy the map.bmp file to /rom0 area with TransMagic etc.  
Save the file over and press the Compile button.  
Transfer to WonderSwan and execute it.  
If you have a description, you will see a doodle, and you can finish it.  
3. Timer is not Synced with Screen Update when the image is disturbed when rolled  
Changes to the VBlank event in the form will be confusing. (In the Rool2 folder)  
Image Viewer development (recolored 24 bit bmp file to 4096 colors)  
1. First  
Create a folder called BmpView. (To save the source of the program developed)  
Launch WWCTool.exe and select Create New File Menu.  
Save the file in BmpView.c in the previous BmpView folder because the save dialog appears.  
2. Setting up the form  
Select the Form tab in the left panel.  
Enter true in the StartClose command line input field.  
Double-click the OnCreate command line input field of Form. (EFormCreate will enter automatically)  
Double-click again to avoid editing screen  
Move to EFormCreate(void), so the part of bold  
void EFormCreate(void)  
{  
chdir("/rom0/");  
ImagePuts(Image0, 0, 0, "test program",  
WHITE, BLACK);  
}  
and enter.  
To the global variable of the edit screen  
UCHAR  
ImageBuf0\[WWC\_FORM\_WIDTH\*WWC\_FORM\_HEIGHT\*32\];  
and enter.  
3. Test 1  
Save the file over and press the Compile button.  
Transfer to WonderSwan and execute it.  
Test program  
If the start value is finished, it will be displayed.  
ImagePuts(Image0, 0, 0, "test program",  
WHITE, BL, ');  
EImage0KeyUp(Key-\>ExUp);  
4.Create file selection part  
Select the Image tab on the left panel.  
Double-click the image0 on the OnKeyUp command line input field. (EImage0KeyUp will be automatically entered)  
Image0  
OnKeyUp EImage0KeyUp  
Image ImageBuf0  
Enabled true  
Enter as above.  
UCHAR FileList\[18\]\[MAXFNAME\];  
int FileListPos;  
and enter.  
Double-click the image0 on the OnKeyUp command line input field.  
void EImage0KeyUp(UINT Keys)  
{  
int Size, n;  
if(Keys & Key-\>ExUp){  
ImageFill(Image0,  
(WHITE\<\<4)\|WHITE);  
Size = FileGetName(FileList,  
"", 18);  
for(n=0;n \< Size;n++){  
FileList\[n\]\[MAXFNAME-1\] = 0;  
ImagePuts(Image0, 0, n, FileList\[n\],  
BLACK, WHITE);  
}  
}  
ImagePuts(Image0, 0, FileListPos,  
FileList\[FileListPos\], BLACK, WHITE);  
if(Keys & Key-\>Up){  
if(FileListPos \> 0){  
FileListPos--;  
}  
}  
if(Keys & Key-\>Down){  
if(FileListPos \< 18-1){  
FileListPos++;  
}  
}  
ImagePuts(Image0, 0, FileListPos,  
FileList\[FileListPos\], WHITE, BLACK);  
/\* if(Keys & Key-\>Enter){  
Image12Fill(0, 0, 0);  
if(Image12LoadFromFile(FileList\[FileListPos\])  
== true){  
Form-\>Color12bit=true;  
Form-\>Focused = 1;  
}  
}\*/  
}  
Enter as above.  
5. Test 2  
Save the file over and press the Compile button.  
Transfer to WonderSwan and execute it.  
The file list is displayed, and it is successful if you finish it when start is enabled.  
Please leave the comment part.  
6. Create image display part  
Select the Image tab on the left panel.  
Double-click the image1 on the OnKeyUp command line input field. (EImage1KeyUp will be automatically entered)  
Image1  
OnKeyUp EImage1KeyUp  
Left Top Coordinate 5 5  
Height 10 10  
Image ImageBuf1  
Image width height 10 10  
Image2  
OnKeyUp  
Left Top Coordinate 5 5  
Height 10 10  
Image ImageBuf2  
Image width height 10 10  
Image3  
OnKeyUp  
Left Top Coordinate 5 5  
Height 10 10  
Image ImageBuf3  
Image width height 10 10  
Enter as above.  
To the global variable of the edit screen  
UCHAR ImageBuf1\[10\*10\*32\];  
UCHAR ImageBuf2\[10\*10\*32\];  
UCHAR ImageBuf3\[10\*10\*32\];  
and enter.  
Double-click the image0 on the OnKeyUp command line input field.  
void EImage1KeyUp(UINT Keys)  
{  
if(Keys & Key-\>ExUp){  
Form-\>Color12bit=false;  
Form-\>Focused = 0;  
}  
if(Keys & Key-\>Right){  
Image1-\>Left++;  
}  
if(Keys & Key-\>Left){  
Image1-\>Left--;  
}  
if(Keys & Key-\>Up){  
Image1-\>Top--;  
}  
if(Keys & Key-\>Down){  
Image1-\>Top++;  
}  
if(Keys & Key-\>Esc){  
FormViewChange(!Form-\>TateView);  
Form-\>Color12bit=false;  
Form-\>Focused = 0;  
EImage0KeyUp(Key-\>ExUp);  
}  
}  
Enter as above.  
7.Finish  
Save the file over and press the Compile button.  
Transfer to WonderSwan and execute it.  
24bit bmp file can be displayed. (Width 256)  
Text Viewer  
See Source Files.  
Technical notes  
Chapter 1 Launching program, ending  
1) Start order at the start of the program  
1.WWCInit();  
2. Initialization of WWCmain  
3.Form-\>OnCreate();  
2) Start order at the end of the program  
1.Form-\>OnClose();  
2.WWCmain End Process  
Chapter 2 Form (WWCForm)  
1)Event  
1.OnCreate  
program Call when startup  
2.OnIdle  
Calling during idling  
3.OnVBlank VBlank Call when it occurs  
4.OnKeyUp  
Call when the key is released  
5.OnClose  
program Call at end  
2)Variable  
1.Width Screen width(vertical display:18)  
Horizontal display:28)  
2.Height  
Screen height (vertical display:28 horizontal display:18)  
3.MouseX Mouse X-axis coordinate  
4.MouseY Mouse Y-axis coordinate  
5.MouseFont  
Mouse Font Data  
6.MouseEnabled Mouse Enabled  
7.Key Key status  
8.StartClose StartClose Start key input  
9.Tateview Vertical Display  
10.FormColor Form Color Display  
11.color12 12bit color mode (use Image1~3)  
12.color Image0-\>Enabled=false  
13. Focused Focus Settings  
Chapter 3 Keys  
Key assignment changes in horizontal display and vertical display.  
1.Up horizontal display:X1 vertical display:Y2  
2.Down horizontal display:X3 vertical display:Y4  
3.Left horizontal display:X4 vertical display:Y1  
4.Right horizontal display:X2 vertical display:Y3  
5.Enter horizontal display: A vertical display: X3  
6.Esc horizontal display:B vertical display:X4  
7.ExUp horizontal display:Y1 vertical display:X2  
8.ExDown horizontal display:Y3 vertical display:B  
9.ExLeft horizontal display:Y4 vertical display:X1  
10.ExRight horizontal display:Y2 vertical display:A  
Chapter 4 Image (WWCImage0~3)  
1)Event  
2)Variable  
1.Top Upper coordinate (character unit)  
2.Left Left coordinate (character unit)  
3.Height sampling (character unit)  
4.Width width (character unit)  
5.Image  
BUFFER WITH IMAGES  
6.ImageTop Image buffer top coordinates (character unit)  
7.ImageLeft Image buffer left coordinate (character unit)  
8.ImageHeight Image buffer height (character unit)  
9.ImageWidth Image buffer width (character-by-character)  
10.Enabled enabled  
Chapter 5 Timer  
1)Event  
1.OnTimer  
Call after repeated time  
2)Variable  
1.Interval Repeat time\[ms\]  
2.Enabled enabled  
Chapter 6 Screen Configuration (Screen)  
1) horizontal position (using screen\_set\_char function)  
\---\|000\|001\|002\|003\|004\|005\|006\|007\|008\|009\|010\|011\|012\|013\|014\|015\|016\|017\|018\|019\|020\|021\|022\|023\|024\|025\|026\|027  
000\|000\|018\|036\|054\|072\|090\|108\|126\|144\|162\|180\|198\|216\|234\|252\|270\|288\|306\|324\|342\|360\|378\|396\|414\|432\|450\|468\|486  
001\|001\|019\|037\|055\|073\|091\|109\|127\|145\|163\|181\|199\|217\|235\|253\|271\|289\|307\|325\|343\|361\|379\|397\|415\|433\|451\|469\|487  
002\|002\|020\|038\|056\|074\|092\|110\|128\|146\|164\|182\|200\|218\|236\|254\|272\|290\|308\|326\|344\|362\|380\|398\|416\|434\|452\|470\|488  
003\|003\|021\|039\|057\|075\|093\|111\|129\|147\|165\|183\|201\|219\|237\|255\|273\|291\|309\|327\|345\|363\|381\|399\|417\|435\|453\|471\|489  
004\|004\|022\|040\|058\|076\|094\|112\|130\|148\|166\|184\|202\|220\|238\|256\|274\|292\|310\|328\|346\|364\|382\|400\|418\|436\|454\|472\|490  
005\|005\|023\|041\|059\|077\|095\|113\|131\|149\|167\|185\|203\|221\|239\|257\|275\|293\|311\|329\|347\|365\|383\|401\|419\|437\|455\|473\|491  
006\|006\|024\|042\|060\|078\|096\|114\|132\|150\|168\|186\|204\|222\|240\|258\|276\|294\|312\|330\|348\|366\|384\|402\|420\|438\|456\|474\|492  
007\|007\|025\|043\|061\|079\|097\|115\|133\|151\|169\|187\|205\|223\|241\|259\|277\|295\|313\|331\|349\|367\|385\|403\|421\|439\|457\|475\|493  
008\|008\|026\|044\|062\|080\|098\|116\|134\|152\|170\|188\|206\|224\|242\|260\|278\|296\|314\|332\|350\|368\|386\|404\|422\|440\|458\|476\|494  
009\|009\|027\|045\|063\|081\|099\|117\|135\|153\|171\|189\|207\|225\|243\|261\|279\|297\|315\|333\|351\|369\|387\|405\|423\|441\|459\|477\|495  
010\|010\|028\|046\|064\|082\|100\|118\|136\|154\|172\|190\|208\|226\|244\|262\|280\|298\|316\|334\|352\|370\|388\|406\|424\|442\|460\|478\|496  
011\|011\|029\|047\|065\|083\|101\|119\|137\|155\|173\|191\|209\|227\|245\|263\|281\|299\|317\|335\|353\|371\|389\|407\|425\|443\|461\|479\|497  
012\|012\|030\|048\|066\|084\|102\|120\|138\|156\|174\|192\|210\|228\|246\|264\|282\|300\|318\|336\|354\|372\|390\|408\|426\|444\|462\|480\|498  
013\|013\|031\|049\|067\|085\|103\|121\|139\|157\|175\|193\|211\|229\|247\|265\|283\|301\|319\|337\|355\|373\|391\|409\|427\|445\|463\|481\|499  
014\|014\|032\|050\|068\|086\|104\|122\|140\|158\|176\|194\|212\|230\|248\|266\|284\|302\|320\|338\|356\|374\|392\|410\|428\|446\|464\|482\|500\|  
015\|015\|033\|051\|069\|087\|105\|123\|141\|159\|177\|195\|213\|231\|249\|267\|285\|303\|321\|339\|357\|375\|393\|411\|429\|447\|465\|483\|501\|  
016\|016\|034\|052\|070\|088\|106\|124\|142\|160\|178\|196\|214\|232\|250\|268\|286\|304\|322\|340\|358\|376\|394\|412\|430\|448\|466\|484\|502\|  
017\|017\|035\|053\|071\|089\|107\|125\|143\|161\|179\|197\|215\|233\|251\|269\|287\|305\|323\|341\|359\|377\|395\|413\|431\|449\|467\|485\|503  
2) Vertical (using screen\_set\_char function)  
\---\|000\|001\|002\|003\|004\|005\|006\|007\|008\|009\|010\|011\|012\|013\|014\|015\|016\|017  
000\|000\|028\|056\|084\|112\|140\|168\|196\|224\|252\|280\|308\|336\|364\|392\|420\|448\|476  
001\|001\|029\|057\|085\|113\|141\|169\|197\|225\|253\|281\|309\|337\|365\|393\|421\|449\|477  
002\|002\|030\|058\|086\|114\|142\|170\|198\|226\|254\|282\|310\|338\|366\|394\|422\|450\|478  
003\|003\|031\|059\|087\|115\|143\|171\|199\|227\|255\|283\|311\|339\|367\|395\|423\|451\|479  
004\|004\|032\|060\|088\|116\|144\|172\|200\|228\|256\|284\|312\|340\|368\|396\|424\|452\|480  
005\|005\|033\|061\|089\|117\|145\|173\|201\|229\|257\|285\|313\|341\|369\|397\|425\|453\|481  
006\|006\|034\|062\|090\|118\|146\|174\|202\|230\|258\|286\|314\|342\|370\|398\|426\|454\|482  
007\|007\|035\|063\|091\|119\|147\|175\|203\|231\|259\|287\|315\|343\|371\|399\|427\|455\|483  
008\|008\|036\|064\|092\|120\|148\|176\|204\|232\|260\|288\|316\|344\|372\|400\|428\|456\|484  
009\|009\|037\|065\|093\|121\|149\|177\|205\|233\|261\|289\|317\|345\|373\|401\|429\|457\|485  
010\|010\|038\|066\|094\|122\|150\|178\|206\|234\|262\|290\|318\|346\|374\|402\|430\|458\|486  
011\|011\|039\|067\|095\|123\|151\|179\|207\|235\|263\|291\|319\|347\|375\|403\|431\|459\|487  
012\|012\|040\|068\|096\|124\|152\|180\|208\|236\|264\|292\|320\|348\|376\|404\|432\|460\|488  
013\|013\|041\|069\|097\|125\|153\|181\|209\|237\|265\|293\|321\|349\|377\|405\|433\|461\|489  
014\|014\|042\|070\|098\|126\|154\|182\|210\|238\|266\|294\|322\|350\|378\|406\|434\|462\|490  
015\|015\|043\|071\|099\|127\|155\|183\|211\|239\|267\|295\|323\|351\|379\|407\|435\|463\|491  
016\|016\|044\|072\|100\|128\|156\|184\|212\|240\|268\|296\|324\|352\|380\|408\|436\|464\|492  
017\|017\|045\|073\|101\|129\|157\|185\|213\|241\|269\|297\|325\|353\|381\|409\|437\|465\|493  
018\|018\|046\|074\|102\|130\|158\|186\|214\|242\|270\|298\|326\|354\|382\|410\|438\|466\|494  
019\|019\|047\|075\|103\|131\|159\|187\|215\|243\|271\|299\|327\|355\|383\|411\|439\|467\|495  
020\|020\|048\|076\|104\|132\|160\|188\|216\|244\|272\|300\|328\|356\|384\|412\|440\|468\|496  
021\|021\|049\|077\|105\|133\|161\|189\|217\|245\|273\|301\|329\|357\|385\|413\|441\|469\|497  
022\|022\|050\|078\|106\|134\|162\|190\|218\|246\|274\|302\|330\|358\|386\|414\|442\|470\|498  
023\|023\|051\|079\|107\|135\|163\|191\|219\|247\|275\|303\|331\|359\|387\|415\|443\|471\|499  
024\|024\|052\|080\|108\|136\|164\|192\|220\|248\|276\|304\|332\|360\|388\|416\|444\|472\|500  
025\|025\|053\|081\|109\|137\|165\|193\|221\|249\|277\|305\|333\|361\|389\|417\|445\|473\|501  
026\|026\|054\|082\|110\|138\|166\|194\|222\|250\|278\|306\|334\|362\|390\|418\|446\|474\|502  
027\|027\|055\|083\|111\|139\|167\|195\|223\|251\|279\|307\|335\|363\|391\|419\|447\|475\|503  
3) Relationship with image (WWCImage)  
1.Image? is displayed by regular transfer from the buffer that is reserved by Image?-\>Image to the corresponding screen position.  
2. As a method, Image0-\>Image3-\>Image is transferred to the screen by the wwc\_font\_set\_colordata function after overlapping the image.  
3.Image0-\>Enabled=false, the color specified in Form-\>Color is used instead.  
4.12bit color mode 2 screen  
screen2\_set\_window function limits the display range and switch RGB with wwc\_palette\_set\_color function after VBALNAK.  
(Refresh frequency will be slow from 1/75 to 1/25)  
Chapter 7 Functions  
void MemSet32(void far \*des, UCHAR src,  
int Len);  
Set the Len\*32 bytes src from the beginning of the des.  
void MemCpy32(void far \*des, void far  
\*src, int Len);  
void MemCpy32Roll(void far \*des, void  
far \*src, int Len, void \*End, int RoolLen);  
Copy the Len\*32 bytes from the area of src to the area of des.  
Supports MemCpy32Roll roll.  
void FormClose(void);  
Request to close the form. (program end request)  
void FormViewChange(int Mode);  
Vertical, switch horizontal position.  
Mode=true: vertical,  
Mode=false:side-sided  
key-\>? is updated.  
The contents of Image? are not updated.  
void ImagePutc(TWWC\_IMAGE \*Img, int x,  
int y, UINT Src, UCHAR FColor, UCHAR BColor);  
Draw the character Src to coordinate (x,y) of Img. (You can also specify kanji. )  
The color of the character is FColor, and the background color is specified by BColor.  
void ImagePuts(TWWC\_IMAGE \*Img, int x,  
int y, UCHAR far \*Src, UCHAR FColor, UCHAR BColor);  
void ImagePutsH(TWWC\_IMAGE \*Img, int x,  
int y, UCHAR far \*Src, UCHAR FColor, UCHAR BColor);  
Draw string Src to coordinate (x,y) of Img. (You can also specify kanji. )  
The color of the character is FColor, and the background color is specified by BColor.  
ImagePutsH is vertically written.  
void ImageWPuts(TWWC\_IMAGE \*Img, int x,  
int y, UINT far \*Src, UCHAR FColor, UCHAR BColor);  
void ImageWPutsH(TWWC\_IMAGE \*Img, int  
x, int y, UINT far \*Src, UCHAR FColor, UCHAR BColor);  
Draw string Src to coordinate (x,y) of Img. (You can also specify kanji. )  
The color of the character is FColor, and the background color is specified by BColor.  
The difference between ImagePuts is also treated as one character.  
ImageWPutsH vertically write.  
void ImagePSet(TWWC\_IMAGE \*Img, int x,  
int y, UCHAR Color);  
Img coordinates (x,y) with color.  
void ImageTateYoko(TWWC\_IMAGE \*Img);  
Corrects the content of Img when calling after FormViewChange.  
int ImageLoadFromFile(TWWC\_IMAGE \*Img,  
UCHAR far \*path);  
Load 4 color bmp file specified in Path to Img.  
void ImageFill(TWWC\_IMAGE \*Img, UCHAR  
Color);  
Fill Img with Color color. Specify the color for 8bit (WHITE\<4) \_ WHITE.  
int FileGetName(UCHAR far  
Name\[\]\[MAXFNAME\], UCHAR far \*Path, int Size);  
Place the file name of the folder specified in Path to Size.  
executing screen of WwcTool.exe below

---

[← WWGP catalogue](../README.md)
