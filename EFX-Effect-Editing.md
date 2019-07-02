 # A Quick Primer on EFX
As Documented by Crimson  
Editing by Asterisk
 # Auras

Auras are normally found inside of sections declared as "timl"   
![](https://cdn.discordapp.com/attachments/582956979337560065/595449497807487007/pic1.png)  

The actual start of the aura parameters are usually found around a byte grouping similar to [5] in the picture below  
![](https://cdn.discordapp.com/attachments/582956979337560065/595449526764961792/pic3.png)  

Effects are found after a call to a file path. To test if you have the right path you can null out the path by renaming it and then go in game to see if the blocky effect is the same as your desired change.  
![](https://cdn.discordapp.com/attachments/582956979337560065/595449510927532041/pic2.png)

After you found the right path you will have to look 3 bytes that fall into the RGB of the effect you are looking for, usually followed by with a FF

Colours are in hex code.

 ## Aura Properties (header) 
![](https://cdn.discordapp.com/attachments/582956979337560065/595449526764961792/pic3.png)  

 ### Body part(s) variable [1]
Looks like it will cycle every 32

|Part | ID |
|---------------------------|---|
|none|00|
|head|01|
|body|02|
|head body|03|
|arms|04|
|head arms|05|
|body arms|06|
|head body arms|07|
|waist|08|
|head waist|09|
|body waist|0A|
|head body waist|0B|
|arms waist|0C|
|head arms waist|0D|
|body arms waist|0E|
|head body arms waist|0F|
|legs|10|
|head legs|11|
|body legs|12|
|head body legs|13|
|arms legs|14|
|head arms legs|15|
|waist legs|18|
|body arms legs|16|
|head body arms legs|17|
|head waist legs|19|
|body waist legs|1A|
|head body waist legs|1B|
|arms waist legs|1C|
|head arms waist legs|1D|
|body arms waist legs|1E|
|head body arms waist legs|1F|

 ### Colour [2]  
The RGB Code for the Aura's colour is found on the section bracketed [2].

For special colour cycling auras they are located elsewhere. 
Such a rainbow effect can be found on: \vfx\efx\otomo_TU\ot044\ot044_001  
![](https://cdn.discordapp.com/attachments/582956979337560065/595452968451440640/pic4v1.png)
![](https://cdn.discordapp.com/attachments/582956979337560065/595483697566842917/pic6.png)
The last byte can change the area of the glow [4a]
Known combinations that are unique:  

| Byte | Area |
|----|-------------------|
| 3F | Full area cover|
| 3E | Medium area cover|
| 3D | Light area cover|
| 4C 3F | Smallest lines cover [4b]|

 ### Brightness [3]  
 
Changes the intensity of the aura
  
| Byte | Result |
|------| --------------|
| 00-3C	| None | 
| 3D | VERY DIM | 
| 3E | Really Dim | 
| 3F | Dim | 
| 40 | Medium | 
| 41 | Bright | 
| 42 | Really Bright | 
| 43 | VERY BRIGHT | 
| 44+ | Blindingly Bright | 
| 7C | Pastel | 
| FF | Pigment | 
  
Some of this are illustrated here:  
![](https://cdn.discordapp.com/attachments/582956979337560065/595483697566842917/pic6.png)