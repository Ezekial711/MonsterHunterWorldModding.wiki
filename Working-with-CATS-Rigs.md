![](https://cdn.discordapp.com/attachments/521438182311460879/875109897333788712/TinyLogo.fw.png)

## Importing the Base Skeleton:
To make a CAT Rig in the first place you'll need some skeleton as reference. Ideally you'd import a MHW skeleton so that Bone Functions and general structure can be transferred back automatically. For this purpose you need to have Blender 2.79 and the MHW Model Importer.

In Blender import with the setting Animation Armature:
![](https://cdn.discordapp.com/attachments/203237859040165889/891369440489385984/1.png)

Export in FBX Format:
![](https://cdn.discordapp.com/attachments/203237859040165889/891369444067119115/2.png)

For CATs animations, you probably want Z-Up and -Y-Forward. MHW Models in Blender are Y-Up, Z-Forward. So export from blender with Y-Up and Z-Forward settings, and import in 3dMax with Z-Up and -Y Forward Settings.

Otherwise if you just want to use the default settings you can simply rotate things after the fact from the Root Bone (rotate it 90 degrees on the X-Axis):
![](https://cdn.discordapp.com/attachments/203237859040165889/891369449326788638/3.png)
![](https://cdn.discordapp.com/attachments/203237859040165889/891369529471541359/4.png)

On helpers find the CAT Object
![](https://cdn.discordapp.com/attachments/203237859040165889/891369533728784394/5.png)

Click and Drag under the monster
![](https://cdn.discordapp.com/attachments/203237859040165889/891369538896154714/6.png)

Rename it to BoneFunction. ( for ease of use later )
![](https://cdn.discordapp.com/attachments/203237859040165889/891369543916740638/7.png)

Create a Pelvis from the Menu
![](https://cdn.discordapp.com/attachments/203237859040165889/891369548710805524/8.png)

Rename the Pelvis to 000 and align its pivot to the bones.000 pivot
![](https://cdn.discordapp.com/attachments/203237859040165889/891369553693667338/9.png)

Now add the geometry that the monster needs and align each bone the same way ( as well as renaming it )
![](https://cdn.discordapp.com/attachments/203237859040165889/891369559465013258/10.png)

Once done select your mesh, go to utilities and hit more 
![](https://cdn.discordapp.com/attachments/203237859040165889/891369563327955004/11.png)

Find from the Menu "Skin Utilities
![](https://cdn.discordapp.com/attachments/203237859040165889/891369567652286504/12.png)"

While clicking your mesh click extract skin data to mesh 
![](https://cdn.discordapp.com/attachments/203237859040165889/891369571972436069/13.png)

This will create a clone that seems empty but keeps the weight data from the original , go to your original mesh and delete the skin
![](https://cdn.discordapp.com/attachments/203237859040165889/891369576334495744/14.png)

Add a new skin 
![](https://cdn.discordapp.com/attachments/203237859040165889/891369580650430464/15.png)

And add all the new bones you've created 
![](https://cdn.discordapp.com/attachments/203237859040165889/891369584895098950/16.png)

Select both and click import skin data ( then click match by name and should be done )
![](https://cdn.discordapp.com/attachments/203237859040165889/891369588850311270/17.png)

And done ( now you actually have to animate the CAT Rig, when done export back to FBX)
![](https://cdn.discordapp.com/attachments/203237859040165889/891369593178828810/18.png)

When exporting back to FBX simply export with the same settings you imported, and in blender import with the settings you exported.