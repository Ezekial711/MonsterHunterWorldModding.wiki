Install Blender to the default location. [Download Blender](https://www.blender.org/download/)

Download Asterisk's Plugin. [Asterisk's Plugin is Located Here](https://github.com/AsteriskAmpersand/Mod3-MHW-Importer)

A more extensive video tutorial into importing models. [Covers some common issues and most of the workflow and plugin properties.](https://www.youtube.com/watch?v=_jmbTEJFiFA)

It's companion tutorial covering linking materials and textures to it. [Covers basic mrl3 editing.](https://www.youtube.com/watch?v=nw9ePnwuK3c)

For this example, I will be replacing the Kjarr para Insect glaive with a custom model
[![Image 1](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender2.79)/image_1.png?raw=true)]

With my model the mesh is a separate object but the steps will be nearly the same either way
[![Image 2](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender2.79)/image_2.png?raw=true)]

1) Select the base object; the one you want to delete the mesh of
In my case “bs_rod012 000 LOD 1”

[![Image 3](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender2.79)/image_3.png?raw=true)]
 
2) Put the object in ”Edit Mode” via the bottom tab

[![Image 4](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender2.79)/image_4.png?raw=true)]


3) Make sure all the vertices are selected on the base model
If they’re not all selected, then disable “Limit Selection to Visible” on the bottom tab. You’ll notice that you can see some extra points that weren’t visible before

 [![Image 5](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender2.79)/image_5.png?raw=true)]

[![Image 6](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender2.79)/image_6.png?raw=true)]
[![Image 7](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender2.79)/image_7.png?raw=true)] 

4) Press “B” on your keyboard, then click and drag across the object
After this, while still in edit mode press “X”
Then click vertices, and poof. The model will disappear

[![Image 8](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender2.79)/image_8.png?raw=true)]
[![Image 9](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender2.79)/image_9.png?raw=true)]
[![Image 10](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender2.79)/image_10.png?raw=true)]

5) Finally, you can merge the meshes
Shift+Left Click your object (or the mesh if its separate like in my case) and Shift+Left click the original object in that order
If you did it properly it will look like this (if your mesh was separate only the bs_rod would be highlighted)

[![Image 11](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender2.79)/image_11.png?raw=true)]

6) Go to the left side bar and click ”Join”
If done properly your model’s mesh should override the original.
You can see how the mesh was transferred from “Untitled” to “bs_rod012 000 LOD 1”

[![Image 12](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender2.79)/image_12.png?raw=true)]
[![Image 13](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Quick-Guide-to-Importing-Custom-Models-(Blender2.79)/image_13.png?raw=true)]

By: Miralis#0773