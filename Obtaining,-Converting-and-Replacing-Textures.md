1. So, in most folders that contain a mod3 file there are a myriad of files. Tex files are the texture files, and there are a few with different functionality. I mainly work with weapons, but will try to explain what they each do. Most of my knowledge is from ZephyAlurus or through messing around. 

**BML.TEX** – This is a Bitmap texture, most models have this, and is what you’ll be editing most of the time.

**BM.TEX** – Bitmap texture that uses semi-transparent materials. You see these a lot on monsters, for example it’s how they display damage like scars on a monster.

**CMM.TEX** – Textures that determine what areas can be color customizable on armor. On Charge blade it effects where the yellow/red phial colors appear. So if I put it on a blade, it'll flash yellow/red on the blade as I hit stuff in sword mode. 

**NM.TEX** – Normal Map texture, creates depth on textures without having to add vertices. 

**EM.TEX** – Emission map textures, controls where light is emitted. 

**RMT.TEX** – RMT files stand for Roughness, Metallicness and Transparency (Subsurface Scattering or SSS) mapping.

Each channel corresponds to one of the properties.

Red correpsonds to SSS. The lower the value the more SSS will apply to the painted area. The curve is not uniform on most of the samples I have checked. it's very aggressive around the 200 mark. 180 and 220 are EXTREMELY different comapred to 140 to 180 for example and the converse also holds at 220 and 255 being extremely similar.

Green corresponds to metallicness, this aplies a dark highly reflective tint to the area. The higher the value the more it's darkened and the more it will reflect.

Blue corresponds to roughness. I haven't found any file making major use of it.

On top of the mapping the way the mappings are applied (SSS radius and green darkness tinting) are also controlled by the mrl3. Different mrl3 have this values in different locations within the material's float array.

An important note to keep in mind is that because SSS is maxed at 0 making a black RMT is not the same as no RMT. A pure red RMT is equivalent to null RMT.

**FM.TEX** – Fur textures. Can give glass textures depending on what you do

**XM.TEX** – Specular Map which controls reflections. 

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