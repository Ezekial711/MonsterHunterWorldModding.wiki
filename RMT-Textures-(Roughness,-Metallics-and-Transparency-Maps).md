RMT files stand for Roughness, Metallicness and Transparency mapping.

This is an RMT file for MHW:

![](https://media.discordapp.net/attachments/521438182311460879/539428669182181396/unknown.png?width=843&height=579)

Each channel corresponds to one of the properties.

**Red correpsonds to Roughness.** This is an example of a MHW Roughness texture:

![](https://media.discordapp.net/attachments/521438182311460879/539429007100477480/unknown.png?width=798&height=580)

Lower values will indicate that the surface is glossy, while higher values make the area more matte. The curve is not uniform on most of the samples I have checked. it's very aggressive around the 200 mark. 180 and 220 are EXTREMELY different comapred to 140 to 180 for example and the converse also holds at 220 and 255 being extremely similar.

**Green corresponds to metalness.** This is an example of a MHW metalness texture:

![](https://media.discordapp.net/attachments/521438182311460879/539429630474453003/unknown.png?width=818&height=580)

This applies a dark highly reflective tint to the area. The higher the value the more it's darkened and the more it will reflect.

While it's true, it makes the area darker, it has a reason. It literally is the metalness of the object. White = the area is metallic, black = the area is dielectric. Since it's PBR (physical base rendering) this will make an impact on how the light is reflected, thus making it "darker". Usually areas that are metallic are painted with very light, desaturated colors in the albedo.

**Blue corresponds to Transparency.** This is an example of a MHW transparency texture:

![](https://media.discordapp.net/attachments/521438182311460879/539430015515885578/unknown.png?width=825&height=580)

This is rarely used by MHW much, which is what gives it some of its style. Adds transparency to the model, typically used for lighting through a mesh. 

On top of the mapping the way the mappings are applied (roughness radius and green darkness tinting) are also controlled by the mrl3. Different mrl3 have this values in different locations within the material's float array.

An important note to keep in mind is that because roughness is maxed at 0 making a black RMT is not the same as no RMT. A pure red RMT is equivalent to null RMT.

Specially, as for RMT textures, check the original DXT1 typed RMT texture file by using an hex editor and find the first 0x16 or 0x17. If it is 0x16, edit the new .tex file converted by texture convert tool at the same offset from 0x17 to 0x16, or you will get wrong looking of your item model(may look oily). No way to avoid this situation so far.

_Credit to Ezekial, Asterisk and Starflare_