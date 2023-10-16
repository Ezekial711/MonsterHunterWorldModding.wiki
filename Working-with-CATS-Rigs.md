[![Image 1](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Working-with-CATS-Rigs/image_1.png?raw=true)]

## Importing the Base Skeleton:
To make a CAT Rig in the first place you'll need some skeleton as reference. Ideally you'd import a MHW skeleton so that Bone Functions and general structure can be transferred back automatically. For this purpose you need to have Blender 2.79 and the MHW Model Importer.

In Blender import with the setting Animation Armature:
[![Image 2](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Working-with-CATS-Rigs/image_2.png?raw=true)]

Export in FBX Format:
[![Image 3](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Working-with-CATS-Rigs/image_3.png?raw=true)]

For CATs animations, you probably want Z-Up and -Y-Forward. MHW Models in Blender are Y-Up, Z-Forward. So export from blender with Y-Up and Z-Forward settings, and import in 3dMax with Z-Up and -Y Forward Settings.

Otherwise if you just want to use the default settings you can simply rotate things after the fact from the Root Bone (rotate it 90 degrees on the X-Axis):
[![Image 4](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Working-with-CATS-Rigs/image_4.png?raw=true)]
[![Image 5](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Working-with-CATS-Rigs/image_5.png?raw=true)]

On helpers find the CAT Object
[![Image 6](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Working-with-CATS-Rigs/image_6.png?raw=true)]

Click and Drag under the monster
[![Image 7](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Working-with-CATS-Rigs/image_7.png?raw=true)]

Rename it to BoneFunction. ( for ease of use later )
[![Image 8](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Working-with-CATS-Rigs/image_8.png?raw=true)]

Create a Pelvis from the Menu
[![Image 9](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Working-with-CATS-Rigs/image_9.png?raw=true)]

Rename the Pelvis to 000 and align its pivot to the bones.000 pivot
[![Image 10](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Working-with-CATS-Rigs/image_10.png?raw=true)]

Now add the geometry that the monster needs and align each bone the same way ( as well as renaming it )
[![Image 11](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Working-with-CATS-Rigs/image_11.png?raw=true)]

Once done select your mesh, go to utilities and hit more 
[![Image 12](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Working-with-CATS-Rigs/image_12.png?raw=true)]

Find from the Menu "Skin Utilities
[![Image 13](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Working-with-CATS-Rigs/image_13.png?raw=true)]"

While clicking your mesh click extract skin data to mesh 
[![Image 14](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Working-with-CATS-Rigs/image_14.png?raw=true)]

This will create a clone that seems empty but keeps the weight data from the original , go to your original mesh and delete the skin
[![Image 15](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Working-with-CATS-Rigs/image_15.png?raw=true)]

Add a new skin 
[![Image 16](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Working-with-CATS-Rigs/image_16.png?raw=true)]

And add all the new bones you've created 
[![Image 17](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Working-with-CATS-Rigs/image_17.png?raw=true)]

Select both and click import skin data ( then click match by name and should be done )
[![Image 18](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Working-with-CATS-Rigs/image_18.png?raw=true)]

And done ( now you actually have to animate the CAT Rig, when done export back to FBX)
[![Image 19](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Working-with-CATS-Rigs/image_19.png?raw=true)]

When exporting back to FBX simply export with the same settings you imported, and in blender import with the settings you exported.