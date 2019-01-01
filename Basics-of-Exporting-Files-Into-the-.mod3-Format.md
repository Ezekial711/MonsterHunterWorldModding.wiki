1. Install Blender to the default location. [Download Blender](https://www.blender.org/download/)

2. Download CrazyT’s tool. [CrazyT's Tool Is Located Here](https://www.nexusmods.com/monsterhunterworld/mods/242)

3. Unzip CrazyT’s tool, and double click the start.bat

4. It should open blender, from here look for a resource for the model you wish to work on, the most accurate one is at this link: https://github.com/ZephyAlurus/MHW-Texture-Editing-Documentation/wiki/Identifying-Textures

5. Next navigate to the file you wish to edit. For this tutorial I am going to use the quiver for the black diablos bow, which is bow008, and located in MHW/chunk/chunk0/wp/bow/bow008/mod

6. For the quiver I am going to select ya008.mod3 which is in that directory. I will start by going to file and selecting “mod3” under import.  

![](https://cdn.discordapp.com/attachments/504364778630807562/526816812231426049/unknown.png)

7. Next I will open the mod3 file after locating it in the blender system.
 
![](https://cdn.discordapp.com/attachments/504364778630807562/526816904124563482/unknown.png)

8. If you need more meshparts than what is available in lod1 for whatever reason, you can unselect the option for import highest LOD.
  
![](https://cdn.discordapp.com/attachments/504364778630807562/526816936911306757/unknown.png)

9. As we can see the model has appeared in the viewer.  

![](https://cdn.discordapp.com/attachments/504364778630807562/526816971266850829/unknown.png)

10. From here I am going to import the model I want to bring in, I am going to do file -> import -> obj for my personal file. I’m going to be using a model made after the bag used for the BOTW bow in Monster Hunter Generations Ultimate 

![](https://cdn.discordapp.com/attachments/504364778630807562/526817006461386772/unknown.png)

11. As we can see they’re clipping, as they should. I’ve been lucky in this instance that they have lined up so well. If you need to readjust it I will go over functions at the end of this tutorial in a separate section.

12. Find the model hierarchy window on the right side.  

![](https://cdn.discordapp.com/attachments/504364778630807562/526817035708268605/unknown.png)

13. You can see my object I brought in, “ID_0_SkinnedCharacter13…” and the two objects that are in LOD1 of the original MHW model labeled “MyObject.00000.f637401c” with the second being an increment up so 000001. In this particular model the arrows and quiver are separate. They are separate because the arrows actually bounce around in the quiver, unlike my personal model, where they are fused together into a solid object, so I have some work to do to split them, but I will handle that in a different section. For the purpose of this, I already have two mesh parts made from the other sections.

14. Rename the 00000 part by double clicking the name, copying the name in the process. In my example, I named the original mod3 quiver “quiver” and named my personal quiver, “MyObject.00000.f637401c”
 
![](https://cdn.discordapp.com/attachments/504364778630807562/526817074119704636/unknown.png)

15. Repeat this for other mesh parts.

![](https://cdn.discordapp.com/attachments/504364778630807562/526817102586445824/unknown.png) 

16. Select your part in object or edit mode, and go to the modifier tab.  

![](https://cdn.discordapp.com/attachments/504364778630807562/526817132995149825/unknown.png)

17. Hit the dropdown menu and select armature. Under the new armature menu, select the dialogue box next to the yellow box, and select the main armature.  

![](https://cdn.discordapp.com/attachments/504364778630807562/526817169166565376/unknown.png)

18. Next in the hierarchy find the original part and open the vertex group spot to find which bones the meshes are connected. In my case the quiver is linked to Bone.0003.

![](https://cdn.discordapp.com/attachments/504364778630807562/526817192730427398/unknown.png)
  
19. In edit mode, go to the vertex data tab while your personal part is selected and add a blank vertex group by hitting the plus (denoted in bottom left of this picture).

![](https://cdn.discordapp.com/attachments/504364778630807562/526817221922652182/unknown.png)  

20. Rename “Group” to whatever the bone was in the original, in my case Bone.0003, and hit apply. If you do not see an apply button below ensure you are in edit mode.
 
![](https://cdn.discordapp.com/attachments/504364778630807562/526817262036975621/unknown.png)

21. Repeat these steps for other parts you have. 

22. Delete the renamed parts such as “quiver” and “arrows” by right clicking and deleting.

23. Export mod3 file by going to file -> export -> mod3.

24. Select force LOD 1 if you wish what you brought in to be the only thing that shows in game (Usually the case)

Select export normal if you want normal textures (Usually the case)

Select export bones (usually want this)

These are the traditional export settings I use on weapons:

![](https://cdn.discordapp.com/attachments/504364778630807562/526818740441186334/unknown.png)

25. Move the file into your nativePC folder that corresponds with the chunk layout and name it the same as before. Your model should be in game now.

![](https://cdn.discordapp.com/attachments/504364778630807562/526817303560585237/unknown.png)