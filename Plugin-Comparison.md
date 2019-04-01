The aim of this section is to provide a thorough comparison between the [CrazyT's Plugin](https://github.com/TheCrazyT/BlenderMhwModelImporter) and [Asterisk's Plugin](https://github.com/AsteriskAmpersand/Mod3-MHW-Importer).

# Overview
## [TheCrazyT's Plugin](https://github.com/TheCrazyT/BlenderMhwModelImporter)

TheCrazyT's plugin was the first importer-exporter plugin available, it's a mostly direct port of PredatorCZ's 3dsMAX plugin. This has been the only plugin for mod3 editing mod3 models for MHW for a long time and was what sparked almost the entirety of modelling research and documentation. However, as it was written before the format was fully understood and there were numerous significant voids in the knowledge base it wasn't possible to create a true importer-exporter.  

The plugin operates by keeping a link to the original file being imported, and at export time performing careful surgery over the data of the original file. Structures that haven't changed are left untouched and counts and offsets are recalculated on a need-to-work basis. The main advantage is that unknown structures are preserved untouched so the chances of functional results were on paper much higher than defaulting unknowns to 0.

## [Asterisk's Plugin](https://github.com/AsteriskAmpersand/Mod3-MHW-Importer)

AsteriskAmpersand's plugin was developed after more research had been performed on the peculiarities of MHW's model format. Most explicit design decisions were made from the experiences with the CrazyT's plugin and informal modder survey's regarding wanted features. Special care was put on error reporting functionalities for understandable actionable errors. It was written after a significant corpus of documentation had been amassed and as a result it has a number of improvements in terms of editing capabilities compared to CrazyT's plugin.

The plugin is a true importer-exporter, it keeps no links to the original files, it's entirely self contained. The import process deserializes a mod3 file into a full object structure which it then maps entirely to blender classes and properties. The export process performs this in reverse, it serializes blender data and creates an entirely new file. Unknown fields are tied to blender custom properties (in particular ID properties which blender saves to intermediate formats such as fbx and blend) and can be edited from blender itself, or copied between objects without having to resort to a hex editor.

# Feature Comparison
|Feature|TheCrazyT's Plugin|Asterisk's Plugin|
|--|--|--|
| Mesh Editing | Limited to Number of Meshes of the Original | Unlimited meshes, does not need originals. Requires setting properties |
| Skeleton Editing | Not possible | Fully supported as a tree of empties, including [extension](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/Skeleton-Extension-(Theoretical-and-Untested)) and major editing |
| Pose Editing | Only saves mesh changes and not skeleton positions | [Possible through an intermediate unsupported script](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/Creating-a-Posable-Skeleton) |
| Weight Editing | Loads weights as they are, silently drops 4th and 8th weights | Full weight editing and [custom notation](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/Asterisk's-Plugin-Advanced-Features#explicit-negatives) for explicit negatives |
| Custom Property Editing | Supported for LOD and Blocktype | Supported for all properties including Materials |
| Normal Editing | Supported on Write through Export Normals | Supported on Read and Write through Export Split Normals  |
| Tangent Editing | Impossible due to Blender Lacking the capabilities | Impossible due to Blender Lacking the capabilities |
| Blend Compatibility | .blend files are local only and must keep a live link to the original | .blend files can be freely exchanged as they are self contained and do not rely on the original mod3 at all |
| Misc | Bone and Mesh names have to match originals | Bone and Mesh names are arbitrary and can be freely changed |
##  Mesh Editing 
##  Skeleton Editing 
##  Pose Editing 
##  Weight Editing 
##  Custom Property Editing 
##  Normal Editing 
##  Tangent Editing 
##  Blend Compatibility 
##  Misc
# Mixing Plugins
