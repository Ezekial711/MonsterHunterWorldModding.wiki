## Textures with [Paint.NET](https://www.getpaint.net/download.html)
## Updates
UPDATE: 9/11/2020

### **PSA: Make sure you have the latest version of Paint.NET** 

There is a bug with sRGB color space on .dds files that will cause colors to appear incorrectly when opening files and saving files that have sRGB color space. 

I got the bug fixed, but you need to update Paint.NET in the settings. 

**If you downloaded Paint.NET after August 4th 2020, you already have the update and can ignore this.**

![Update Paint.NET](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/images/paintnet_update_psa.png?raw=true)

UPDATE: 7/7/2020 - Added Modify Channels plugin and clarified some wording. I will be cleaning up this article a bit more when I have time.

## Introduction
**Guide by NSACloud2#5771**

This is a general guide to textures in Monster Hunter World using [Paint.NET](https://www.getpaint.net/download.html).

Paint.NET is a image editor similar to Photoshop and GIMP. It has no relation to MS Paint. It is free and has native support for editing .dds files which is needed for editing or saving new textures.
You can download it [here.](https://www.getpaint.net/download.html)

### Recommended Plugins
___
With some plugins, [Paint.NET](https://www.getpaint.net/download.html) is just as capable an editor as Photoshop. There are many other useful plugins but these are the ones I use the most.
### [Boltbait's Plugin Pack](https://forums.getpaint.net/topic/113220-boltbaits-plugin-pack-for-pdn-v4210-and-beyond-updated-february-23-2020/)
This pack adds many features that are useful for texturing.
### [Alpha Mask Import](https://forums.getpaint.net/topic/1854-alpha-mask-import-plugin-20/)
This allows you to import greyscale textures to be used as an alpha mask. The page says the plugin is out of date, you can ignore that, it still works fine.
### [Normal Map Plus](https://forums.getpaint.net/topic/111602-normalmapplus-codelab-implementation/)
This plugin allows you to generate normal maps from an existing texture, very useful if you don't have a normal map or if your normal map is in a non standard format. 

### [Modify Channels](https://forums.getpaint.net/topic/110805-modify-channels-v102-2017-02-19/)
This plugin allows you to manipulate color channels. Can be used to swap color channel assignments.


### Getting Started
___
Start by opening your texture. You can do this by going to File > Open, or by dragging the file onto the editor. If you want to edit existing .tex files, you must convert them into .dds files first. See [here](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/Editing-Armor-Textures-(PS---Gimp)#mhw-texture-converter) for info.

![Screenshot1](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/images/Screenshot1.png?raw=true)

Once you have your texture into the editor, the general image editing tools can be found in the top left and are fairly self explanatory. 

Remember that all textures must be a power of two (512x512, 1024x1024, 2048x1024, etc.) You can resize images by going to Image > Resize.

#### BML (Diffuse/Color Map)

There are no special steps required for the color map texture. When you are done making changes, click File > Save As and change the filetype to "Direct Draw Surface (DDS) (.dds)". After you hit save, a window with settings will pop up. 

![Screenshot2](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/images/Screenshot2.png?raw=true)

Change the type to "BC1 (Linear, DXT1)". If your texture has transparency, change the type to "BC7 (Linear, DX 11+)". Make sure "Generate Mip Maps" is checked. Once you hit OK, your file is saved and you can convert it back into a .tex file using Jodo's Tex Converter.
#### NM (Normal Map)

For the normal map texture, make sure that it is in the standard format.

![Screenshot3](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/images/Screenshot3.png?raw=true)

![Screenshot4](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/images/Screenshot4.png?raw=true)

If it does not look like the image on the bottom, use Normal Map Plus to generate a normal map. You can access Normal Map Plus by going to Effects > Stylise > Normal Map Plus. You can change the settings around but the default settings are usually good enough.
 
After you have a standard normal map, hit Save As and change the type to "BC5 (Linear, Unsigned)". This removes the blue channel and converts it into a format usable by Monster Hunter. Convert it back into a .tex file using Jodo's Tex Converter.

![Screenshot5](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/images/Screenshot5.png?raw=true)

#### RMT (Roughness, Metal, Transparency Map)

An RMT consists of three color channels that control aspects of how a material is rendered.

Red controls roughness. The higher the value, the less glossy the material will appear. A red RGB value of 30 will be very glossy, while a value of 230 will have almost no gloss.

Green controls metalness. This is how reflective the material will look. The higher the value, the more reflective the material will be. A green RGB value of 30 will not be very reflective, while a value of 230 will be very reflective.

Blue controls transparency and subsurface scattering. It is not used often so I wont get into it.


#### Splitting an Image Into Color Channels

Paint.NET by default does not have support for editing specific color channels, but it is easy to split each color channel into it's own layer for individual editing.

To do this, create two duplicates of the layer your texture is on. Double click on each of the layers and rename them to Red, Green and Blue. Change the Blend mode for each of them from "Normal" to "Additive".

![Screenshot14](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/images/Screenshot14.png?raw=true)

For each of the layers, go to Adjustments > Curves. Change Transfer Map to "RGB". Click "Reset", then uncheck the box for the color that you want on its own. Click on the control point in the top right corner and drag it to the bottom right corner. 

This removes the color channels of the other two color channels that were selected. See screenshot for reference.

![Screenshot6](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/images/Screenshot6.png?raw=true)

Once you have a layer for each color channel, you should save the file as a .pdn, so you can go back to it if you make a mistake.

You can now edit each color channel individually.

#### Creating an RMT Texture

This process will vary depending on the textures that you have. If you have a black and white specular map, you can use it a base for an RMT. 

![Screenshot7](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/images/Screenshot7.png?raw=true)![Screenshot8](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/images/Screenshot8.png?raw=true)

Go to Adjustments > Curves and drag the green and blue channels all the way down. This will get you an approximated roughness map. 

Remember that the darker the the area is, the glossier it will be. If the majority of the texture is black, you should invert the colors of your black and white specular map and repeat this process.

You may have to make it brighter or darker in spots but it works as a starting point for the roughness.

For metalness, you will either have to paint it yourself or repurpose another map to use as the green channel.

The blue channel (transparency) should be completely black unless you are doing something with transparency.

A finished RMT texture should look something like this. This is from the Fading Blossom LBG.

![Screenshot9](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/images/Screenshot9.png?raw=true)

After you're done, hit Save As and save your file as a ".pdn". This will allow you to come back and make changes if necessary. 

Save the file as a ".dds" and change the type to "BC1 (Linear, DXT1)". 
When prompted to, flatten the file. This removes all of the layers, which is why you should save as a ".pdn" first. Convert it back into a .tex file using Jodo's Tex Converter.

#### CMM (Color Mask Map)

The CMM file controls how colors will be assigned to a texture. This usually applies to armor pigments. The more red an area is, the more an area will be affected by armor pigment. If you make a CMM entirely black, changing armor pigment will have no effect on the color.

Here is a BML and CMM side by side.

![Screenshot10](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/images/Screenshot10.png?raw=true)![Screenshot11](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/images/Screenshot11.png?raw=true)

This is how the CMM looks in game.

![Screenshot12](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/images/Screenshot12.png?raw=true)![Screenshot13](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/images/Screenshot13.png?raw=true)

When you are done with your CMM, save it as .dds with the type set to "BC7 (Linear, DX11+)".
Convert it back into a .tex file using Jodo's Tex Converter.

### Other Texture Types
___
This guide covers the most important and commonly used texture types. See these pages for more information on other texture types.

#### [EM (Emission Map)](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/EM-Textures-(Emission-Maps))
#### [FM (Fur Map)](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/FM-Textures-(Fur-Maps))
#### [XM (Specular Map)](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/XM-Textures-(Specular-Maps))
