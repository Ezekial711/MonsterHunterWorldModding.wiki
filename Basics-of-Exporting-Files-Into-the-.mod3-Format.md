1. Install Blender to the default location. [Download Blender](https://www.blender.org/download/)

2. Download Asterisk's Plugin. [Asterisk's Plugin is Located Here](https://github.com/AsteriskAmpersand/Mod3-MHW-Importer)

3. Install the blender plugin as you would any other.
![](https://media.discordapp.net/attachments/521438182311460879/562409274848837652/unknown.png)
![](https://media.discordapp.net/attachments/521438182311460879/562409402389233674/unknown.png)

4. It should then appear under file -> open once you activate it in the user prefs. From here look for a resource for the model you wish to work on, you can find resources on this wiki.

5. Next navigate to the file you wish to edit. For this tutorial I am going to use the Divine Slasher, which is swo001, located in chunk0/wp/swo/swo001/mod/

6. For the actual sword I am going to select the swo001.mod3, not the saya (that's the sheath). 

![](https://media.discordapp.net/attachments/521438182311460879/562410274129313844/unknown.png)

7. Next I will open the mod3 file after locating it in the blender system.
 
![](https://media.discordapp.net/attachments/521438182311460879/562410236732768263/unknown.png)

8. If you need more meshparts than what is available in lod1 for whatever reason, you can unselect the option for import highest LOD.
  
![](https://media.discordapp.net/attachments/521438182311460879/562410487070064661/unknown.png)

9. As we can see the model has appeared in the viewer.  

![](https://media.discordapp.net/attachments/521438182311460879/562410630578176011/unknown.png)

10. From here I am going to import the model I want to bring in, I am going to do file -> import -> fbx for my personal file. I’m going to be using a model based on the Sword of Omens from Thundercats, because it's amusing. 

![](https://media.discordapp.net/attachments/521438182311460879/562411048024539146/unknown.png)

11. As we can see they’re clipping, as they should. I’ve been lucky in this instance that they have lined up so well. If you need to readjust it I will go over functions at the end of this tutorial in a separate section. Unfortunately the blade isn't long enough so I'm going to go ahead and extend it, but I won't show that in this tutorial.

12. Find the model hierarchy window on the right side.  

![](https://media.discordapp.net/attachments/521438182311460879/562416384458489879/unknown.png)

13. You can see my object I brought in, “untitlesdsdd”, the original MHW sword mesh, "swo001 000 LOD1" and the armature for the sword, "swo001 Armature".

14. Rename the new model the same as the original MHW mesh. In my example, I named the original mod3 sword "sss” and named my personal sword, “swo001 000 LOD 1”
 
![](https://media.discordapp.net/attachments/521438182311460879/562416992200687626/unknown.png)

15. Repeat this for other mesh parts if needed.

16. Select your part in object or edit mode, and go to the object data tab.  
![](https://media.discordapp.net/attachments/521438182311460879/562418955751522323/unknown.png)

17. Under Vertex Groups add a group and name it the same as the original swo001 000 LOD 1. In my case I just had one bone called Bone.003. 

![](https://media.discordapp.net/attachments/521438182311460879/562419267744563223/unknown.png)

18. Go into edit mode and hit 'a' to select all.

![](https://media.discordapp.net/attachments/521438182311460879/562419476608450560/unknown.png)
  
19. While in edit mode hit assign under Vertex Groups while both the mesh you want assigned to the group is selected, and the Bone is selected. 

![](https://media.discordapp.net/attachments/521438182311460879/562419805794336789/unknown.png?width=812&height=565)

20.  Repeat these steps for other parts/bones you have.

21.  Delete the renamed parts such as “sss” by right clicking and deleting.

22. Check that everything is weighted by selecting your object and switching to weight paint mode. Verifying everything is red. 

![](https://media.discordapp.net/attachments/521438182311460879/562420119989649413/unknown.png?width=812&height=731)

23. Export mod3 file by going to file -> export -> mod3.

24. Select force LOD 1 if you wish what you brought in to be the only thing that shows in game (Usually the case)

Select export normal if you want normal textures (Usually the case)

Select export bones (usually want this)

These are the traditional export settings I use on weapons:

![](https://media.discordapp.net/attachments/521438182311460879/562420344959270915/unknown.png)

25. Move the file into your nativePC folder that corresponds with the chunk layout and name it the same as before. Your model should be in game now.

![](https://media.discordapp.net/attachments/521438182311460879/562458344946794526/unknown.png?width=812&height=852)