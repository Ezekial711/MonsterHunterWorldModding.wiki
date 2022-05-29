[![Free Hyper-Kinetics](https://cdn.discordapp.com/attachments/521438182311460879/875109896562044948/HKLogo.fw.png)](https://github.com/AsteriskAmpersand/MHW-Free-HyperKinetics#introduction)

Free Hyperkinetics is a Blender Extension for editing MHW's LMT, TIML and EFX files. Free Hyperkinetics consists of 3 interconected modules. The titular Free Hyperkinectics (FreeHK) which consists of an extension of Blender's skeleton, actions and fcurves to MHW LMT animations and tracks. Independent TIML Works (IndependentTW) which extends Blender's actions and keyframes to MHW TIML animations and tracks. And finally an extension to Blender's node system to unify the  two and interact with MHW Animation metadata hierarchies.

FreeHK attempts to be a WYISWYG tool. Whenever the exporter has to fill in missing data it will attempt to do so in a way that it matches what's visible in blender. In cases where the metadata conflicts with what's presented it will defer to what's visible. There's tools for ensuring visual and metadata coincide and also to coerce visuals to fall in line with metadata, and it's possible to change exporter settings to modify part of this behaviour.

This documentation assumes a baseline understanding of animations and blender's terminology. Basic concepts relating to how to acquire or make base animations are not covered. This guide focuses on taking a finalized animation and bringing it to MHW.

Be sure to familiarize yourself with the following documentation pages:
 * [FreeHK Terminology](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/FreeHK-Terminology)
 * [IndependentTW Terminology](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/IndependentTW-Terminology)
 * [FreeHK Property Notes](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/FreeHK-Property-Notes)
 * [FreeHK Graphs](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/FreeHK-Graphs)
 * [FreeHK and IndependentTW Good Practices](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/FreeHK-and-IndependentTW-Good-Practices)
 * [FreeHK and IndependentTW Importer and Exporter Settings](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/FreeHK-and-IndependentTW-Importer-and-Exporter-Settings)