So sometimes there are points where upon export your UVs get shot in weird directions. This is because the exporter cannot handle edges that share vertices. For example, if you have a cube, each corner is shared with 3 separate planes. For Monster hunter, you need to force it to have three separate vertices in that corner, so each plane gets its own. 

1. Open a second viewpower by dragging the symbol in the top right of your 3d viewport to the left
  
![](https://cdn.discordapp.com/attachments/504364778630807562/526820132714971158/unknown.png)

2. In the new viewport select “UV/image editor” in the window options.  

![](https://cdn.discordapp.com/attachments/504364778630807562/526820192228212736/unknown.png)

3. Next select editor mode in the “3D View” viewport  

![](https://cdn.discordapp.com/attachments/504364778630807562/526820255683837958/unknown.png)

4. In the UV viewport, select Keep UV and edit mode mesh in sync, as well as the edge select, as shown.  

![](https://cdn.discordapp.com/attachments/504364778630807562/526820295546241035/unknown.png)

5. Press “a” over the uv view to unselect everything. 

6. Select edges that may be seams. You can tell if when you select a single edge, other parts get selected as well. 
 
![](https://cdn.discordapp.com/attachments/504364778630807562/526820343864885250/unknown.png)

7. Once one is selected, under UV hit Seams from islands  

![](https://cdn.discordapp.com/attachments/504364778630807562/526820379495497738/unknown.png)

8. Next hover over the 3d viewer and hit space. It should bring up a dialogue window, type “select similar” and hit the command highlighted below. 

![](https://cdn.discordapp.com/attachments/504364778630807562/526820409363005451/unknown.png)

9. Another dialogue will appear, hit seam  

![](https://cdn.discordapp.com/attachments/504364778630807562/526820444850880513/unknown.png)

If you do not get the seam option, you need to be in line selection mode ![](https://cdn.discordapp.com/attachments/521438182311460879/529664999963099136/unknown.png)

10. All seams will now be highlighted in the uv viewer now.  

![](https://cdn.discordapp.com/attachments/504364778630807562/526820477658726404/unknown.png)

11. Now hover over the 3D viewer and hit “v” then “esc”. This will separate these vertices. 

12. If the rip command (v) didn’t work, hover over the 3d space and hit space, then search for “edge split”.

13. Uvs seams should now be split.
