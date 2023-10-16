The following section is extremely theoretical and has virtually no testing. Feel free to contact *&#7932 on the Modding Discord if you manage to obtain actual results in game or make progress in this regard. This tutorial assumes you are using Asterisk's importer-exporter plugin

Pick the skeleton you want to extend with "borrowed bones". For demonstration purposes Azure Starlord is shown.  

[![Image 1](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Skeleton-Extension-(Theoretical-and-Untested)/image_1.png?raw=true)]

Pick the doner skeleton. In this case the Xeno'Jiiva Male Armour.  

[![Image 2](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Skeleton-Extension-(Theoretical-and-Untested)/image_2.png?raw=true)]

Find the last common bone. In this case Bone.003 on the doner matches Bone.003 on the recipient.  

[![Image 3](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Skeleton-Extension-(Theoretical-and-Untested)/image_3.png?raw=true)]

In the hierarchy identify the root bones that parent all of the bones you want to transplant.

[![Image 4](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Skeleton-Extension-(Theoretical-and-Untested)/image_4.png?raw=true)]

Select only the parent bones.

[![Image 5](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Skeleton-Extension-(Theoretical-and-Untested)/image_5.png?raw=true)]

Clear Parent while keeping the transformation.

[![Image 6](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Skeleton-Extension-(Theoretical-and-Untested)/image_6.png?raw=true)]

Clean the new bone trees as needed (removing bones you don't want to transplant from them. In this case we didn't need to do so.

[![Image 7](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Skeleton-Extension-(Theoretical-and-Untested)/image_7.png?raw=true)]

Paste it on the recipient scene.

[![Image 8](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Skeleton-Extension-(Theoretical-and-Untested)/image_8.png?raw=true)]

First select the child bone.

[![Image 9](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Skeleton-Extension-(Theoretical-and-Untested)/image_9.png?raw=true)]

Then select the parent bone. And use the Set Parent Command.

[![Image 10](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Skeleton-Extension-(Theoretical-and-Untested)/image_10.png?raw=true)]

This is much easier if the meshes are hidden however as stray selection will mess the parenting process.

[![Image 11](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Skeleton-Extension-(Theoretical-and-Untested)/image_11.png?raw=true)]