# Outdated Article

This article is outdated and kept for archival purposes.   
Use the 
[CrAs-T (Mrl3) Material Editor](https://github.com/AsteriskAmpersand/Material-Editing/releases) instead.

[Documentation for the editor can be found here as well.](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/CrAs-T-MRL3-Editor-User-Guide)  

# Expanding MRL3 Reference List

Thanks to RyuNStage and Jodo from the DMQW Modding group and TheCrazyT for their research and documentation without which this wouldn't be possible.

## Pre-Requisites:
  * 010 Hex Editor.
  * [TheCrazyT mrl3 Research Template](https://github.com/TheCrazyT/MHW-Research).
  * The relevant mrl3 for the mod3 you are editing.

## Expand Counts, Update Reference:

Open the mrl3 in 010, run the mrl3 template on it

[![Image 1](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Expanding-MRL3-Reference-List/image_1.png?raw=true)]

In the Header section locate the texture count

[![Image 2](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Expanding-MRL3-Reference-List/image_2.png?raw=true)]

Increase count by 1

[![Image 3](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Expanding-MRL3-Reference-List/image_3.png?raw=true)]

Locate the material offset

[![Image 4](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Expanding-MRL3-Reference-List/image_4.png?raw=true)]

And increase it by 0x110

[![Image 5](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Expanding-MRL3-Reference-List/image_5.png?raw=true)]

For each Material entry on the mrl3 go to the startAddr

[![Image 6](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Expanding-MRL3-Reference-List/image_6.png?raw=true)]

and increase it by 0x110

[![Image 7](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Expanding-MRL3-Reference-List/image_7.png?raw=true)]

You must do this for each material in the mrl3 (in this case there are only 2 some mrl3 can go far higher like 5 or even more

[![Image 8](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Expanding-MRL3-Reference-List/image_8.png?raw=true)]
[![Image 9](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Expanding-MRL3-Reference-List/image_9.png?raw=true)]

## Insert a new entry into the array

Go to the last texture on the texture list

[![Image 10](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Expanding-MRL3-Reference-List/image_10.png?raw=true)]

Place your cursor in the edge between blocks (blue and cyan here) and use the edit>insert>insert bytes option

[![Image 11](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Expanding-MRL3-Reference-List/image_11.png?raw=true)]

Insert 0x110 bytes (110 hex)

[![Image 12](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Expanding-MRL3-Reference-List/image_12.png?raw=true)]

Copy the entire previous texture entry (including and SPECIALLY the weird symbols at the start)

[![Image 13](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Expanding-MRL3-Reference-List/image_13.png?raw=true)]

Paste them on the newly created space

[![Image 14](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Expanding-MRL3-Reference-List/image_14.png?raw=true)]

Give it the route of the new map you are introducing (in this case an EM)

[![Image 15](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Expanding-MRL3-Reference-List/image_15.png?raw=true)]

Re-run the template so things update

[![Image 16](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Expanding-MRL3-Reference-List/image_16.png?raw=true)]

## Reference the new map as an argument

Each UnknS2A is a material, in this particular example I know only the first material matters. You might need to do this in only one of the materials or in multiple of them depending on what you are adding and what model it's tied to.

[![Image 17](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Expanding-MRL3-Reference-List/image_17.png?raw=true)]

On the sub list of unknS find the index of the map you wish to change, for weapons entry number 3 is the Emissions Map.
Change it's texid to the index of our added map in this case 11 (there were 10 texture ids before and we added 1 so our new map is in 11)

[![Image 18](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Expanding-MRL3-Reference-List/image_18.png?raw=true)]

And we are done.