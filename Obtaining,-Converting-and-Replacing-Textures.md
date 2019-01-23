1. So, in most folders that contain a mod3 file there are a myriad of files. Tex files are the texture files, and there are a few with different functionality. I mainly work with weapons, but will try to explain what they each do. Most of my knowledge is from ZephyAlurus or through messing around. 

**BML.TEX** – Bitmap texture. More detailed rundown [Here.](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/BML-(BM)-Textures-(Bit-Maps))

**BM.TEX** – Bitmap texture that uses semi-transparent materials. More detailed rundown [Here.](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/BML-(BM)-Textures-(Bit-Maps))

**CMM.TEX** – Color Map File. More detailed rundown [Here.](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/CMM-Textures-(Color-Maps))

**NM.TEX** – Normal Map texture. More detailed rundown [Here.](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/NM-Textures-(Normal-Maps))

**EM.TEX** – Emission map texture. More detailed rundown [Here.](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/EM-Textures-(Emission-Maps))

**RMT.TEX** – Roughness, Metallicness and Transparency texture. More detailed rundown [Here.](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/RMT-Textures-(Roughness,-Metallics-and-Transparency-Maps))

**FM.TEX** – Fur texture. More detailed rundown [Here.](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/FM-Textures-(Fur-Maps))

**XM.TEX** – Specular texture. More detailed rundown [Here.](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/XM-Textures-(Specular-Maps))

2. These TEX files are all just dds files with part of the data moved to a weird location so people can’t just open them up as are. So you need a converter to convert the tex to a dds file: https://www.nexusmods.com/monsterhunterworld/mods/440

![](https://cdn.discordapp.com/attachments/504364778630807562/526830126013612102/unknown.png)

3. Drop the tex file onto the exe file and it will automatically convert it into a DDS, and add which type of compression was used. From this you can open it up in photoshop or GIMP, using plugins that are referenced on the texture converter description. 

![](https://cdn.discordapp.com/attachments/504364778630807562/526830427579875338/unknown.png)

4. This will give you a dds file you can edit with gimp/photoshop provided you have the right plugins for it.

[Gimp dds plugin](https://code.google.com/archive/p/gimp-dds/)

[Intel Photoshop dds plugin](https://software.intel.com/en-us/articles/intel-texture-works-plugin)

[NVIDIA photoshop dds plugin](https://developer.nvidia.com/nvidia-texture-tools-adobe-photoshop)

5. To convert to a tex file, all you need to do is drop the dds file onto the tex converter, and it will turn it into a tex file that you can rename to match the original file and place into your nativePC directory. 

![](https://cdn.discordapp.com/attachments/504364778630807562/526831450914291712/unknown.png)

6. To find textures, a good list is located here: https://github.com/ZephyAlurus/MHW-Texture-Editing-Documentation/wiki/Identifying-Textures 

# Note:

If you do this a lot, you may want to make Jodo's tool the default program for .tex files. To do this you would right click a tex file and select open with:

![](https://cdn.discordapp.com/attachments/504364778630807562/526834087487602691/unknown.png)

Then you would hit More Apps and scroll to the bottom to find "Look for another app on this PC"

![](https://cdn.discordapp.com/attachments/504364778630807562/526834330463502336/unknown.png)

Then you would find where you placed the jodo exe, and open that. In my case I just threw it in downloads, but it wouldn't be ill advised to put it in documents/program files/desktop.

![](https://media.discordapp.net/attachments/504364778630807562/526834233918881804/unknown.png)