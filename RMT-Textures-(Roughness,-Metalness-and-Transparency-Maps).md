RMT files stand for Roughness, Metalness and Transparency mapping.

This is an RMT file for MHW:

![](https://media.discordapp.net/attachments/521438182311460879/539428669182181396/unknown.png?width=843&height=579)

Each channel corresponds to one of the properties.

**Red correpsonds to Roughness.** This is an example of a MHW Roughness texture:

![](https://media.discordapp.net/attachments/521438182311460879/539429007100477480/unknown.png?width=798&height=580)

Lower values will indicate that the surface is glossy, while higher values make the area more matte. The curve is not uniform on most of the samples I have checked. it's very aggressive around the 200 mark. 180 and 220 are EXTREMELY different compared to 140 to 180 for example and the converse also holds at 220 and 255 being extremely similar.

**Green corresponds to Metalness.** This is an example of a MHW metalness texture:

![](https://media.discordapp.net/attachments/521438182311460879/539429630474453003/unknown.png?width=818&height=580)

This applies a dark highly reflective tint to the area. The higher the value the more it's darkened and the more it will reflect.

While it's true, it makes the area darker, it has a reason. It literally is the metalness of the object. White = the area is metallic, black = the area is dielectric. Since it's PBR (physical base rendering) this will make an impact on how the light is reflected, thus making it "darker". Usually areas that are metallic are painted with very light, desaturated colors in the albedo.

**Blue corresponds to Translucency.** This is an example of a MHW translucency texture:

![](https://media.discordapp.net/attachments/521438182311460879/539430015515885578/unknown.png?width=825&height=580)

This is rarely used by MHW much, which is what gives it some of its style. Adds transparency to the model, typically used for lighting through a mesh. 

On top of the mapping the way the mappings are applied (roughness radius and green darkness tinting) are also controlled by the mrl3. Different mrl3 have this values in different locations within the material's float array.

An important note to keep in mind is that because roughness is maxed at 0 making a black RMT is not the same as no RMT. A pure red RMT is equivalent to null RMT.

**Alpha corresponds to Subsurface Scattering.** This is an example of a MHW Subsurface Scattering texture:

![](https://raw.githubusercontent.com/Ezekial711/MonsterHunterWorldModding/master/images/Subsurface%203.png)

This is used for setting a gradient limit on the Translucency texture (Blue channel). We can see it on Velkhana's wings, so if we see them against the sunlight the tips of her wings seem translucent, meanwhile the center and closer parts to her body are less bright.

We can see an example of this on a Petal:

![](https://raw.githubusercontent.com/Ezekial711/MonsterHunterWorldModding/master/images/Subsurface%202.png)

![](https://raw.githubusercontent.com/Ezekial711/MonsterHunterWorldModding/master/images/Subsurface%201.png)

It's important to point out, without Blue channel, Alpha channel will not show any difference. Also, RMT with Alpha channel must have the same DDS format BML Textures has. 

_Credit to Ezekial, Asterisk, Starflare and Akkokoro_

