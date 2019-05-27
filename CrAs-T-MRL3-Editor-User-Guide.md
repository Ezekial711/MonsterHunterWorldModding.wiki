 # Introduction
The CrAs-T MRL3 editor (written by AsteriskAmpersand based on the documentation for the mrl3 files authored by TheCrazyT, and after whom the editor is named) is a GUI editor for MRL3 files that is intended to replace the usage of 010 Templates for a fully open sourced application with no software requirements outside itself. The latest version can always be found here: [Asterisk Ampersand's Material-Editing Repo Releases](https://github.com/AsteriskAmpersand/Material-Editing/releases).

 # Sections
The editor consists of three areas:
![](https://cdn.discordapp.com/attachments/521438182311460879/582445709626703880/unknown.png)

 ## 1. The Compendium:
The compendium is a listing of all materials which in turn list in what files said material can be found. This is useful if you know what material your mod3 file requires but don't know where it could be coming from. Additionally it's useful for looking for promising sounding materials when trying to fit new materials into objects. Dragging materials from the compendium is one way to populate your **Libraries**.
  
The compendium is initially not populated. To populate the compendium it must be **Rebased** to the root of your chunk (or a folder that contains all of the mrl3 that will be scanned). After populating it through rebasing it's possible to **Extend** the compendium with specific folders or more chunks (in case you don't have them merged). Because the population process takes a considerable amount if performed on a full merged chunk it's recommended to **Save** the compendium so that on future uses of the program it can load it directly from a summary file that expedites the process.

![](https://cdn.discordapp.com/attachments/521438182311460879/582446819523559435/unknown.png)

This operations are all possible from the drop down menu under compendium, or through their related hotkeys.

The compendium is designed to be unique and simply expanded when additional data is required. It's always saved and loaded from a fixed location in the same folder as the executable and has the filename "compendium.ast". While it's not recommended to edit it directly, in practice it's a json file with a custom fixed structure.

 ## 2. The Library
A library is intended to represent a list of mrl3 files from which you usually take materials to insert into other files. A good mrl3 to have there is the Master_MtList.mrl3 for example. Libraries are focused on being "per-project" resources (for example if editing a big number of bows, or pieces of the same armour set). They can be **created from scratch**, **loaded**, **expanded**, and **saved**.

A library is populated either by manually adding files through the add button or by dragging materials from the compendium. In turn it's possible to drag and drop an entire mrl3 from the library into the editor section, or just a specific material contained therein. In both cases it will add the relevant textures linked to the materials being added to the target file.

![](https://cdn.discordapp.com/attachments/521438182311460879/582449045738487810/unknown.png)

It's possible to save, rename, load and create libraries through the drop down menu. Adding and removing mrl3 from the lirbary is done through the buttons in the library section.

 ## 3. The Editor
