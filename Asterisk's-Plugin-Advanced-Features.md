For most of the features listed here, it's necessary to understand the [documentation notes](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/Mod3-Structure-Notes) as this features deal mostly with controlling the "special" behaviour of some aspects of mod3.

# Skeleton Editing

The following section is extremely theoretical and has virtually no testing. Feel free to contact *&#7932 on the Modding Discord if you manage to obtain actual results in game or make progress in this regard.

Pick the skeleton you want to extend with "borrowed bones". For demonstration purposes Azure Starlord is shown.  

!()[https://cdn.discordapp.com/attachments/521438182311460879/562179786412392468/unknown.png]

Pick the doner skeleton. In this case the Xeno'Jiiva Male Armour.  

![](https://cdn.discordapp.com/attachments/521438182311460879/562179810709733380/unknown.png)

Find the last common bone. In this case Bone.003 on the doner matches Bone.003 on the recipient.  

![](https://cdn.discordapp.com/attachments/521438182311460879/562179829789753345/unknown.png)

In the hierarchy identify the root bones that parent all of the bones you want to transplant.

![](https://cdn.discordapp.com/attachments/521438182311460879/562179835062124544/unknown.png)

Select only the parent bones.

![](https://cdn.discordapp.com/attachments/521438182311460879/562179850186653697/unknown.png)

Clear Parent while keeping the transformation.

![](https://cdn.discordapp.com/attachments/521438182311460879/562179861687304203/unknown.png)

Clean the new bone trees as needed (removing bones you don't want to transplant from them. In this case we didn't need to do so.

![](https://cdn.discordapp.com/attachments/521438182311460879/562179870466113566/unknown.png)

Paste it on the recipient scene.

![](https://cdn.discordapp.com/attachments/521438182311460879/562179882331930634/unknown.png)

First select the child bone.

![](https://cdn.discordapp.com/attachments/521438182311460879/562179897250807808/unknown.png)

Then select the parent bone. And use the Set Parent Command.

![](https://cdn.discordapp.com/attachments/521438182311460879/562179928678727681/unknown.png)

This is much easier if the meshes are hidden however as stray selection will mess the parenting process.

![](https://cdn.discordapp.com/attachments/521438182311460879/562179940792008714/unknown.png)
