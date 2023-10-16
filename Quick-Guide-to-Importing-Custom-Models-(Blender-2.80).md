Asterisk's .mod3 Importer for Blender 2.8 can be downloaded here: https://github.com/AsteriskAmpersand/Mod3-MHW-Importer

For this example, I will be replacing the Azure Rathalos great sword with a custom model in Blender 2.8. Keep in mind that the .mod3 has to be imported first otherwise all visible models currently in the scene will be deleted. 
(you can toggle something as visible or not by clicking this eye in the top right of blender.)

[![Image 1](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender-2.80)/image_1.png?raw=true)]

The first thing you need to do is resize your model and make sure it lines up with the MHW one, mine already matched up well enough but if you need to do this you can do so here

[![Image 2](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender-2.80)/image_2.png?raw=true)]

(This is for most weapons without unique mechanics, such as GL, BG, Swaxe, and CB)
Go over here to check which bone the MHW model is using

[![Image 3](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender-2.80)/image_3.png?raw=true)]

Then add and/or rename an existing bone to match on your model. (double click to edit the name)

[![Image 4](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender-2.80)/image_4.png?raw=true)]
[![Image 5](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender-2.80)/image_5.png?raw=true)]
[![Image 6](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender-2.80)/image_6.png?raw=true)]

After doing this select weight paint, and you’ll be taken into the weight painting mode

[![Image 7](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender-2.80)/image_7.png?raw=true)]

The purpose at this point is to make the entire model a full red weight, you can quickly do this by pressing and holding alt, then left click+drag the cursor away from the model. 

[![Image 8](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender-2.80)/image_8.png?raw=true)]

Now that your model is weighted it will have proper mechanics ingame. The next step is to click on the MHW model, and go into edit mode. 

[![Image 9](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender-2.80)/image_9.png?raw=true)]

Click x, then click delete all vertices. After that is done go back into object mode.

[![Image 10](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender-2.80)/image_10.png?raw=true)]

[![Image 11](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender-2.80)/image_11.png?raw=true)]


The final step is to click on your model, shift+click the MHW, and then press cntrl+j
If done properly you should only see the MHW models name in the top right menu, but your model will be the one visible

[![Image 12](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender-2.80)/image_12.png?raw=true)]

Your now free to export the model, if you want it to appear ingame just follow the file path of the original model. For example, if it’s file path inside the chunk folder was wp/two/two001/mod then yours should have nativePC/wp/two/two001/mod.

If you followed all the steps properly, you’ll end up with something like this. Congrats, you managed to bring your model into MHW. Next step is working on the textures.

[![Image 13](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender-2.80)/image_13.png?raw=true)]

__Tutorial By Miralis#1786__