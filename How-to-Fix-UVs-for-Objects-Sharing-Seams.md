So sometimes there are points where upon export your UVs get shot in weird directions. This is because the exporter cannot handle edges that share vertices. For example, if you have a cube, each corner is shared with 3 separate planes. For Monster hunter, you need to force it to have three separate vertices in that corner, so each plane gets its own. 

1. Open a second viewpower by dragging the symbol in the top right of your 3d viewport to the left
  
[![Image 1](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/How-to-Fix-UVs-for-Objects-Sharing-Seams/image_1.png?raw=true)]

2. In the new viewport select “UV/image editor” in the window options.  

[![Image 2](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/How-to-Fix-UVs-for-Objects-Sharing-Seams/image_2.png?raw=true)]

3. Next select editor mode in the “3D View” viewport  

[![Image 3](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/How-to-Fix-UVs-for-Objects-Sharing-Seams/image_3.png?raw=true)]

4. In the UV viewport, select Keep UV and edit mode mesh in sync, as well as the edge select, as shown.  

[![Image 4](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/How-to-Fix-UVs-for-Objects-Sharing-Seams/image_4.png?raw=true)]

5. Press “a” over the uv view to unselect everything. 

6. Select edges that may be seams. You can tell if when you select a single edge, other parts get selected as well. 
 
[![Image 5](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/How-to-Fix-UVs-for-Objects-Sharing-Seams/image_5.png?raw=true)]

7. Once one is selected, under UV hit Seams from islands  

[![Image 6](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/How-to-Fix-UVs-for-Objects-Sharing-Seams/image_6.png?raw=true)]

8. Next hover over the 3d viewer and hit space. It should bring up a dialogue window, type “select similar” and hit the command highlighted below. 

[![Image 7](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/How-to-Fix-UVs-for-Objects-Sharing-Seams/image_7.png?raw=true)]

9. Another dialogue will appear, hit seam  

[![Image 8](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/How-to-Fix-UVs-for-Objects-Sharing-Seams/image_8.png?raw=true)]

If you do not get the seam option, you need to be in line selection mode [![Image 9](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/How-to-Fix-UVs-for-Objects-Sharing-Seams/image_9.png?raw=true)]

10. All seams will now be highlighted in the uv viewer now.  

[![Image 10](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/How-to-Fix-UVs-for-Objects-Sharing-Seams/image_10.png?raw=true)]

11. Hover over the 3d space and hit space, then search for “edge split”.

12. If the edge split command didn’t work, hover over the 3D viewer and hit “v” then “esc”. This will separate these vertices. 

13. Uvs seams should now be split.
