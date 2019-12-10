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

![](https://media.discordapp.net/attachments/485784545870741541/524400474439286786/unknown.png)

In the Header section locate the texture count

![](https://media.discordapp.net/attachments/485784545870741541/524400548573872139/unknown.png)

Increase count by 1

![](https://media.discordapp.net/attachments/485784545870741541/524400576579239967/unknown.png)

Locate the material offset

![](https://media.discordapp.net/attachments/485784545870741541/524400729054511125/unknown.png)

And increase it by 0x110

![](https://media.discordapp.net/attachments/485784545870741541/524400829445439519/unknown.png)

For each Material entry on the mrl3 go to the startAddr

![](https://media.discordapp.net/attachments/485784545870741541/524401623859068949/unknown.png)

and increase it by 0x110

![](https://media.discordapp.net/attachments/485784545870741541/524401659821031424/unknown.png)

You must do this for each material in the mrl3 (in this case there are only 2 some mrl3 can go far higher like 5 or even more

![](https://media.discordapp.net/attachments/485784545870741541/524401789823352833/unknown.png)
![](https://media.discordapp.net/attachments/485784545870741541/524401811029753856/unknown.png)

## Insert a new entry into the array

Go to the last texture on the texture list

![](https://media.discordapp.net/attachments/485784545870741541/524401028775542785/unknown.png)

Place your cursor in the edge between blocks (blue and cyan here) and use the edit>insert>insert bytes option

![](https://media.discordapp.net/attachments/485784545870741541/524401133641531416/unknown.png)

Insert 0x110 bytes (110 hex)

![](https://media.discordapp.net/attachments/485784545870741541/524401202423660554/unknown.png)

Copy the entire previous texture entry (including and SPECIALLY the weird symbols at the start)

![](https://media.discordapp.net/attachments/485784545870741541/524401284472766466/unknown.png)

Paste them on the newly created space

![](https://media.discordapp.net/attachments/485784545870741541/524401328844308481/unknown.png)

Give it the route of the new map you are introducing (in this case an EM)

![](https://media.discordapp.net/attachments/485784545870741541/524401417822404608/unknown.png)

Re-run the template so things update

![](https://media.discordapp.net/attachments/485784545870741541/524401471178145802/unknown.png)

## Reference the new map as an argument

Each UnknS2A is a material, in this particular example I know only the first material matters. You might need to do this in only one of the materials or in multiple of them depending on what you are adding and what model it's tied to.

![](https://media.discordapp.net/attachments/485784545870741541/524402081918877697/unknown.png)

On the sub list of unknS find the index of the map you wish to change, for weapons entry number 3 is the Emissions Map.
Change it's texid to the index of our added map in this case 11 (there were 10 texture ids before and we added 1 so our new map is in 11)

![](https://media.discordapp.net/attachments/485784545870741541/524402363210137611/unknown.png)

And we are done.