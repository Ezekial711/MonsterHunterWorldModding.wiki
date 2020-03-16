Install Blender to the default location. [Download Blender](https://www.blender.org/download/)

Download Asterisk's Plugin. [Asterisk's Plugin is Located Here](https://github.com/AsteriskAmpersand/Mod3-MHW-Importer/releases)

A more extensive video tutorial into importing models. [Covers some common issues and most of the workflow and plugin properties.](https://www.youtube.com/watch?v=_jmbTEJFiFA)

It's companion tutorial covering linking materials and textures to it. [Covers basic mrl3 editing.](https://www.youtube.com/watch?v=nw9ePnwuK3c)

For this example, I will be replacing the Kjarr para Insect glaive with a custom model
![](https://media.discordapp.net/attachments/521438182311460879/599986208877051917/unknown.png)

With my model the mesh is a separate object but the steps will be nearly the same either way
![](https://media.discordapp.net/attachments/521438182311460879/599986240363692053/unknown.png)

1) Select the base object; the one you want to delete the mesh of
In my case “bs_rod012 000 LOD 1”

![](https://media.discordapp.net/attachments/521438182311460879/599986268595683329/unknown.png)
 
2) Put the object in ”Edit Mode” via the bottom tab

![](https://media.discordapp.net/attachments/521438182311460879/599986293677621270/unknown.png)


3) Make sure all the vertices are selected on the base model
If they’re not all selected, then disable “Limit Selection to Visible” on the bottom tab. You’ll notice that you can see some extra points that weren’t visible before

 ![](https://media.discordapp.net/attachments/521438182311460879/599986317278838835/unknown.png)

![](https://media.discordapp.net/attachments/521438182311460879/599986344147550231/unknown.png)
![](https://media.discordapp.net/attachments/521438182311460879/599986366486675496/unknown.png) 

4) Press “B” on your keyboard, then click and drag across the object
After this, while still in edit mode press “X”
Then click vertices, and poof. The model will disappear

![](https://media.discordapp.net/attachments/521438182311460879/599986417975689242/unknown.png)
![](https://media.discordapp.net/attachments/521438182311460879/599986450703843338/unknown.png)
![](https://media.discordapp.net/attachments/521438182311460879/599986470903873536/unknown.png)

5) Finally, you can merge the meshes
Shift+Left Click your object (or the mesh if its separate like in my case) and Shift+Left click the original object in that order
If you did it properly it will look like this (if your mesh was separate only the bs_rod would be highlighted)

![](https://media.discordapp.net/attachments/521438182311460879/599986493762699274/unknown.png)

6) Go to the left side bar and click ”Join”
If done properly your model’s mesh should override the original.
You can see how the mesh was transferred from “Untitled” to “bs_rod012 000 LOD 1”

![](https://media.discordapp.net/attachments/521438182311460879/599986515782926346/unknown.png)
![](https://media.discordapp.net/attachments/521438182311460879/599986535235846145/unknown.png)

By: Miralis#0773