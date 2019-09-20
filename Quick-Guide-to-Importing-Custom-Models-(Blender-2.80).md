For this example, I will be replacing the Azure Rathalos great sword with a custom model in Blender 2.8. Keep in mind that the .mod3 has to be imported first otherwise all visible models currently in the scene will be deleted. 
(you can toggle something as visible or not by clicking this eye in the top right of blender.)

![](https://media.discordapp.net/attachments/521438182311460879/624429370601242654/unknown.png)

The first thing you need to do is resize your model and make sure it lines up with the MHW one, mine already matched up well enough but if you need to do this you can do so here

![](https://media.discordapp.net/attachments/521438182311460879/624429401391628319/unknown.png)

(This is for most weapons without unique mechanics, such as GL, BG, Swaxe, and CB)
Go over here to check which bone the MHW model is using

![](https://media.discordapp.net/attachments/521438182311460879/624429655591616512/unknown.png)
![](https://media.discordapp.net/attachments/521438182311460879/624429693042688001/unknown.png)

Then add and/or rename an existing bone to match on your model. (double click to edit the name)

![](https://media.discordapp.net/attachments/521438182311460879/624430094299168768/unknown.png)
![](https://media.discordapp.net/attachments/521438182311460879/624430046706139176/unknown.png)
![](https://media.discordapp.net/attachments/521438182311460879/624430123248254999/unknown.png)

After doing this select weight paint, and you’ll be taken into the weight painting mode

![](https://media.discordapp.net/attachments/521438182311460879/624430458955890708/unknown.png)

The purpose at this point is to make the entire model a full red weight, you can quickly do this by pressing and holding alt, then left click+drag the cursor away from the model. 

![](https://media.discordapp.net/attachments/521438182311460879/624430629697749015/unknown.png)

Now that your model is weighted it will have proper mechanics ingame. The next step is to click on the MHW model, and go into edit mode. 

![](https://media.discordapp.net/attachments/521438182311460879/624430759914111027/unknown.png)

Click x, then click delete all vertices. After that is done go back into object mode.

![](https://media.discordapp.net/attachments/521438182311460879/624430875060207616/unknown.png)

![](https://media.discordapp.net/attachments/521438182311460879/624430973622419471/unknown.png)
![](https://media.discordapp.net/attachments/521438182311460879/624430995583664139/unknown.png)

The final step is to click on your model, shift+click the MHW, and then press cntrl+j
If done properly you should only see the MHW models name in the top right menu, but your model will be the one visible

![](https://media.discordapp.net/attachments/521438182311460879/624431311024816171/unknown.png)

Your now free to export the model, if you want it to appear ingame just follow the file path of the original model. For example, if it’s file path inside the chunk folder was wp/two/two001/mod then yours should have nativePC/wp/two/two001/mod.

If you followed all the steps properly, you’ll end up with something like this. Congrats, you managed to bring your model into MHW. Next step is working on the textures.

![](https://media.discordapp.net/attachments/521438182311460879/624431467019239474/unknown.png?width=619&height=676)

__Tutorial By Miralis#1786__