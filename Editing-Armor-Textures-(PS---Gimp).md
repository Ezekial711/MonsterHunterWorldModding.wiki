Monster Hunter World's textures are all in .tex format. Photoshop and Gimp can't open .tex files. To edit the texture using Photoshop or Gimp you'll need to convert the .tex file into a .dds file so the programs can read it. Additionally you'll need plugins for Photoshop and Gimp to be able to read the .dds files.

## MHW Texture Converter
First, you'll need a .tex converter to convert files to .dds. A good converter is ["A Better MHW Texture Converter"](https://www.nexusmods.com/monsterhunterworld/mods/440) By JodoZT.

[[![Image 1](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Editing-Armor-Textures-(PS---Gimp)/image_1.png?raw=true)]](https://cdn.discordapp.com/attachments/500939877551177730/507441355862179850/unknown.png)

After downloading, put MHWTexConverter_by_Jodo.exe in a folder of your choice. It is recommended to be put in a place that is easily accessible and not your MHW directory. This where you generally want to keep all your files you have edited or plan on editing so keeping it away from the MHW directory will make it easier to organize. In addition MHW may be on an SSD and putting editing files in an SSD may not be the best usage of your SSD's space. 

[[![Image 2](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Editing-Armor-Textures-(PS---Gimp)/image_2.png?raw=true)]](https://cdn.discordapp.com/attachments/500939877551177730/507446530547122186/unknown.png)

In this example, we want to edit Kulve Taroth α helm. First drag the helm texture file, f_helm049_0000_BML.tex to MHWTexConverter_by_Jodo.exe. The converter will create a copy of the file and change it to .dds and be placed in the same folder. The original .tex file will not be changed and the new file DXT1_f_helm049_0000.BML.dds is the file you want to open to edit the textures. 

When you are done, you will need to reverse the process and put the .dds into the texture converter to make it into a .tex that Monster Hunter World can recognize.



## Editing with Photoshop

Notice that if any alpha pixel has been shown in your layers, the dds editing tools may not save your extra alpha channel correctly. Remember to preview the alpha channel of your texture before saving if the texture needs alpha channel.

## Editing with GIMP

### DDS plugin with GIMP
Get the .dds plugin for Gimp [here](https://code.google.com/archive/p/gimp-dds/downloads). Drop the plugin into your GIMP plugins directory in C:\Program Files\GIMP 2\lib\gimp\2.0\plug-ins.

Open the selected texture .dds file in GIMP 

### Editing BML files on GIMP

Open the file, do not load pre-existing mipmaps, edit the texture, export as .dds with the compression settings as DXT1 and auto generate mipmaps.




