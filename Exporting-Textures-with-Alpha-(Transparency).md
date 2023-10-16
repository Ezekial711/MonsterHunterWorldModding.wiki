Keep in mind not all mrl3 allow partial or even binary transparency and that this is only one way to get transparency, some models achieve this through different means.

**1.**Open your tex normally, if it has alpha remember to tick "import alpha as a layer".

[![Image 1](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Exporting-Textures-with-Alpha-(Transparency)/image_1.png?raw=true)]

**2.**Create a new layer and apply alpha regions there (black is transparent white is solid gradients are transluscency)

[![Image 2](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Exporting-Textures-with-Alpha-(Transparency)/image_2.png?raw=true)]
[![Image 3](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Exporting-Textures-with-Alpha-(Transparency)/image_3.png?raw=true)]

**3.**In the channels page if you don't already have an alpha channel, duplicate one of the colour channels and name the duplicate Alpha 1

[![Image 4](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Exporting-Textures-with-Alpha-(Transparency)/image_4.png?raw=true)]

**4.**Copy the contents of your alpha layer in Layers into the Alpha Channel in Channels

[![Image 5](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Exporting-Textures-with-Alpha-(Transparency)/image_5.png?raw=true)]

**5.**Delete the alpha layer in layers

[![Image 6](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Exporting-Textures-with-Alpha-(Transparency)/image_6.png?raw=true)]

**6.**Save using the following settings using the Intel Plugin.

[![Image 7](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Exporting-Textures-with-Alpha-(Transparency)/image_7.png?raw=true)]
