So in some places you want transparency, partial or full. One example is the bottle for potions, acc003. In the BM, there is an alpha layer which controls transparency. You notice on the bottle that there's a texture, this is because there is a partial alpha on those parts. For example this is the texture with the alpha layer turned off. But you can see the light gray bits you would want to be partially transparent, so you can see liquid inside: 

![](https://cdn.discordapp.com/attachments/521438182311460879/536219532499484683/unknown.png)

The alpha you would want to apply to this would be a light gray. So in the following image you can see, that the darker the alpha, the more transparent:

![](https://cdn.discordapp.com/attachments/521438182311460879/536219975480901632/unknown.png)

This is the alpha channel on its own: 

![](https://cdn.discordapp.com/attachments/521438182311460879/536220169538764842/unknown.png)

White = not transparent. Black = Fully transparent. Gray = kinda transparent. Experiment a bit and you'll find the right balance for your texture

Keep in mind not all mrl3 allow partial or even binary transparency and that this is only one way to get transparency, some models achieve this through different means.

**1.**Open your tex normally, if it has alpha remember to tick "import alpha as a layer".

![](https://cdn.discordapp.com/attachments/485784545870741541/509221861112938496/unknown.png)

**2.**Create a new layer and apply alpha regions there (black is transparent white is solid gradients are transluscency)

![](https://cdn.discordapp.com/attachments/485784545870741541/509221866481647627/unknown.png)
![](https://cdn.discordapp.com/attachments/485784545870741541/509221882852278283/unknown.png)

**3.**In the channels page if you don't already have an alpha channel, duplicate one of the colour channels and name the duplicate Alpha 1

![](https://cdn.discordapp.com/attachments/485784545870741541/509221898027139084/unknown.png)

**4.**Copy the contents of your alpha layer in Layers into the Alpha Channel in Channels

![](https://cdn.discordapp.com/attachments/485784545870741541/509221912795414558/unknown.png)

**5.**Delete the alpha layer in layers

![](https://cdn.discordapp.com/attachments/485784545870741541/509221940301398016/unknown.png)

**6.**Save using the following settings using the Intel Plugin.

![](https://cdn.discordapp.com/attachments/485784545870741541/509221953114996736/unknown.png)
