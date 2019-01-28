CMM stands for Color Map, I like to describe it as "Everything not traditional to game textures" so weight glows controlled by different statuses, custom coloring on armor, glowing during specific points, etc.

## On armor

This is a CMM Texture for armor:

![](https://media.discordapp.net/attachments/521438182311460879/539436481714978833/unknown.png)

Textures that determine what areas can be color customizable on armor. Red and green channels are enabled for alpha and gamma suits respectively. It is best to just make these channels white.

## On weapons
* On Charge blade it effects where the yellow/red phial colors appear. 

This is a CMM texture for a charge blade: 

![](https://media.discordapp.net/attachments/521438182311460879/539437954943287316/unknown.png)

Alpha mainly controls where the glowing occurs: 

![](https://media.discordapp.net/attachments/521438182311460879/539438331503575040/unknown.png)

You can see very clearly in the bottom right the classic phial texture that glows and shoots out. This looks white, but it's actually gray. Alpha decides how much light gets through. Black will make zero glow through. White will allow a lot of light through. 

This is the same map with the alpha turned off: 

![](https://media.discordapp.net/attachments/521438182311460879/539438934422192138/unknown.png?width=917&height=580)

You can see there is some color here, that is additional color that is allowed through on the blade. The best example is actually the Kushala's CMM: 

![](https://media.discordapp.net/attachments/521438182311460879/539439472782082078/unknown.png)

* On Insect glaive it's used as an emission-map(EM) texture. The Alpha(transparency) channel will affect brightness of kinsect-type light. And the RGB channels are used just as EM texture usages.