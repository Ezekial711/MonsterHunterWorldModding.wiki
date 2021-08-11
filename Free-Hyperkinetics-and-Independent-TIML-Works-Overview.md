# Free Hyperkinetics

Free Hyperkinetics is a Blender Extension for editing MHW's LMT, TIML and EFX files. Free Hyperkinetics consists of 3 interconected modules. The titular Free Hyperkinectics (FreeHK) which consists of an extension of Blender's skeleton, actions and fcurves to MHW LMT animations and tracks. Independent TIML Works (IndependentTW) which extends Blender's actions and keyframes to MHW TIML animations and tracks. And finally an extension to Blender's node system to unify the  two and interact with MHW Animation metadata hierarchies.

FreeHK attempts to be a WYISWYG tool. Whenever the exporter has to fill in missing data it will attempt to do so in a way that it matches what's visible in blender. In cases where the metadata conflicts with what's presented it will defer to what's visible. There's tools for ensuring visual and metadata coincide and also to coerce visuals to fall in line with metadata, and it's possible to change exporter settings to modify part of this behaviour.

This documentation assumes a baseline understanding of animations and blender's terminology. Basic concepts relating to how to acquire or make base animations are not covered. This guide focuses on taking a finalised animation and bringing it to MHW.

  * [FreeHK Terminology](#freehk-terminology)
    + [Star Type](#star-type)
    + [Transform](#transform)
    + [Custom F-Curve](#custom-f-curve)
    + [Folded Animation](#folded-animation)
    + [Tethering](#tethering)
    + [Reference Frame](#reference-frame)
    + [Animation Basis](#animation-basis)
    + [Encodings](#encodings)
      - [Base Encodings](#base-encodings)
      - [Location and Scale Encodings](#location-and-scale-encodings)
      - [Rotation Encodings](#rotation-encodings)
    + [Synchronization](#synchronization)
  * [IndependentTW Terminology](#independenttw-terminology)
    + [Timeline Parameter](#timeline-parameter)
    + [TIML Remapping](#timl-remapping)
- [IndependentTW](#independenttw)
  * [IndependentTW Parameters](#independenttw-parameters)
  * [IndependentTW TIML Controller](#independenttw-timl-controller)
- [FreeHK](#freehk)
  * [LMT Bone Functions](#lmt-bone-functions)
  * [LMT Auto-Error Fixing](#lmt-auto-error-fixing)
- [FreeHK Graphs](#freehk-graphs)
  * [FreeHK Nodes](#freehk-nodes)
  * [IndependentTW Nodes](#independenttw-nodes)
  * [EFX Nodes](#efx-nodes)
- [Good Practices](#good-practices)
  * [LMT Good Practices](#lmt-good-practices)
    + [Reference Frame](#reference-frame-1)
    + [Basis Frame](#basis-frame)
    + [LMT Synchronicity](#lmt-synchronicity)
    + [LMT Full Channels](#lmt-full-channels)
    + [Explicit Encoding Types](#explicit-encoding-types)
    + [Bone Function Setting](#bone-function-setting)
    + [Missing Bone Function Preservation](#missing-bone-function-preservation)
  * [TIML Good Practices](#timl-good-practices)
    + [Self Reference Avoidance](#self-reference-avoidance)
- [Importer Options](#importer-options)
  * [Mod3 Importer](#mod3-importer)
  * [LMT Importer](#lmt-importer)
    + [Clear Actions before Import](#clear-actions-before-import)
    + [Use Selectetd Tree](#use-selectetd-tree)
    + [Collapse Tree Nodes](#collapse-tree-nodes)
    + [Remove Buffer Type](#remove-buffer-type)
    + [Filter Animation Range](#filter-animation-range)
      - [Include Parents](#include-parents)
      - [Include Siblings](#include-siblings)
    + [Tether to Skeleton](#tether-to-skeleton)
  * [TIML/EFX Importer](#timl-efx-importer)
    + [Estimate Remap](#estimate-remap)
- [Export Settings](#export-settings)
  * [Error Handling](#error-handling)
  * [Descriptiveness](#descriptiveness)
  * [Filter Errors Output](#filter-errors-output)

### Table of Contents

### FreeHK Terminology
#### Star Type
The star or asterisk type of an action is simply a setting which tells the Blender UI, the node and exporter systems to identify an action as either a generic blender action, a TIML Action or an LMT Action. LMTs contain both TIML and LMT Actions, TIMLS and EFX contain TIML actions.

The UI will not show properties and operations that do not belong to the correct asterisk type. If you think you are missing tools or properties, or an action does not show on the node editor drop downs, remember to check it's the correct asterisk type.

#### Transform
A grouping of tracks/fcurves with the same data path, differing only in array index. Tracks in Blender correspond to a transform's specific axis. For example a quaternion rotation consists of up to 4 tracks, each track is one axis of the transform. The transform is the quaternion rotation as a whole.

Blender does not have the concept of a transform, so information on transforms is stored on its constituent tracks. FreeHK's Encodign and Bone Function properties are Transform level properties.

#### Custom F-Curve
Blender engine does not allow adding properties to tracks. As a result FreeHK uses a workaround to assign properties to tracks. However this requires the user to manually add this properties in user created curves. This process is referred to as Customizing F-Curves. 

#### Folded Animation
Under normal circumstances an animation can only have one track per transform's axis. The LMT format however has no such limitation. To get around this limitation FreeHK introduces animation folding. An animation that would have a repeated track in the LMT file instead is assigned array indices such that there is no repetition. To edit the second copy of the track the MAIN/FOLDED toggle can be used to set the secondary set of tracks as the main ones and animate normally. This switch can then be reversed through the same toggle.

To create a second track compatible with FreeHK system simply use the Fold Selected F-Curves Button.

#### Tethering
Because blender does not have the concept of animating deltas and animates based on the bone's root instead of the head (contrary to MTFramework) it's necessary to perform certain operations for imported to visually match their in-game results. A tether is an armature tied to an animation which the FreeHK system keeps track separate from blender usual action linking.

Asssigning an action to a skeleton is not enough for an animation to display properly, the action must additionally be "tethered with updates" through the "Transfer & Update" button. When dealing with an animation that already modifies a skeleton, such as user created animations, one must assign the tether without updates so that FreeHK knows that the animation is tied to the skeleton through the "Transfer Tethers" button.

Additionally for this cases it's recommended to use the "Update Bone Functions" so that the relevant tracks self-assign the bone functions from the skeleton (this does require the skeleton to be assigned bone functions).

#### Reference Frame
The reference frame is a special frame used by LMT animations for blending purposes. The reference frame is any keyframe at time 0. This frame is stored separate from other frames in the transform. Tracks, even without keyframes will have one at time 0. When talking about the number of frames in a track, the reference frame is not counted. A track without any frames is never produced by the importer.

Because this frames are not directly used sometimes they might have aberrant states. If an animation looks bizarre at time 0 it's because the game is not using the reference frames for blending with other animations for one reason or another, it's not an importer error.

#### Animation Basis
Animations in MHW store additional information about their root transform's end state. Tracks for the skeleton's root have an additional frame one past the animatiton end for rotation and translation transformations (scale transforms don't have this extra frame). This frame is used for calculating animation chaining. This frame is also omitted when counting a track's number of frames.

For folded animations the Basis has not-fully-understood values. It will be added to all root tracks but in case they differ it will take the value from the track which is lower on the action list (in most cases the one-past the last frame of the folded root transform). 

#### Encodings
When exporting animations one must convert the animations to numerical values that can be crammed into files. Because storing animations "as is" from modelling software would take cataclysmics amount of space, compression schemes are used. On more advanced encoding schemes, data is transformed in ways such that information loss is minimized. In the LMT format specification, data is just chopped off to fit in less space by losing precision. The exact way this data is chopped off is determined by the encoding of the transform. There are 12 encoding types:

##### Base Encodings
 * Vector Key (1)
 * Rotation Key (2)

##### Location and Scale Encodings
 * Float Key (3)
 * Short LERP (4)
 * Byte LERP (5)
 
 ##### Rotation Encodings
 * 14-bit Quaternion Key (6)
 * 7-bit Quaternion LERP (7)
 * Monoaxial X 14-bit Quaternion LERP (11)
 * Monoaxial Y 14-bit Quaternion LERP (12)
 * Monoaxial Z 14-bit Quaternion LERP (13)
 * 11-bit Quaternion LERP (14)
 * 9-bit Quaternion LERP (15)

The first two are reserved for transformations without keyframes. The following 3 for Location and Scale transforms and finally the last are reserved for rotations. We highlight types 11 to 13 which correspond to rotatioons on a single axis. When setting a transform to encode under this, the remaining two axis will be omitted.

Animations can be stored raw keys (or just Keys in the listing above) or as a parameter in an interpolation (LERP). Interpolating allows storing the "ends" of a transform and treating a keyframe as a percentage of the way from one extreme to the other, potentially adding precision.

However under most circumstances Float Key for Location and Scale and 14-bit Quaternion Key will be the ones to minimize exporting error (formally this is called Quantization Error). The button "Maximize Encodings" will set all tracks without an explicit encoding to the maximum quality encoding that their transform type allows. To maximize the quality of all tracks one must first "Clear Encodings" and then "Maximize Encodings". In general maximizing the encoding is not really desirable or necesary. "Clear Encodings" allows the exporter to auto-detect quality level, and it tries to approximate the same criteria used by ingame animations.

Astute observers will note that there are no encodings for Euler Rotations. This are automatically converted by the exporter into their quaternion equivalent. Care must be taken when exporting Euler Rotations as an insufficient number of explicit inbetween frames might result in incorrect results. The "Resample Selected FCurves" button is useful for this purpose (or manually adding inbetween points, at least two per full turn). 

#### Synchronization
A transform is said to be synchronous if all of it's individual tracks have keyframes at the same time intervals. The LMT format requires transforms to be synchronous. Furthermore it requires transforms to be complete. This means each possible axis of the transform has data on it. The exporter completes missing channels with 0s (in tether space) and missing frames through Blender's existing track interpolation. It's also possible to use the "Synchronize Keyframes" button to explicitly generate the missing frames.

### IndependentTW Terminology
#### Timeline Parameter
TIMLs are not animations proper. They are transformation timelines. MHW TIMLs act as "modifiers" for other objects such as EFX, models, materials, flags, etc. TIML animate properties as an animation does, but because of this layer of "transferability" TIMLs need some way to "connect" with the target of their edits.

Timeline properties declare what family of objects the properties will modify. Each Timeline Property has a subset of properties which can be animated (this list is collected from ingame relations, it's still possible to animate properties not found normally under a timeline property but odds are the game will ignore them). 

#### TIML Remapping
Because one of the most common uses for TIMLs is to modify the position of objects (efx, colliders, etc). The IndependentTW engine allows mapping commonly used geometry transformations to blender properties. This is done both on import and export. Because of how this relationship hold in terms of usability and how blender animation system operates the UI might be confusing.

The TIML Remapping list visible on the tools menu indicates what the Blender properties will be mapped to when exporting. If one wants to "switch the properties around visually", the remap properties button (plus F6 to access the operator's options) will allow swapping the properties around within blender. The remapping on the panel only determines where Blender native properties are mapped to, it does not affect the tracks themselves.


## IndependentTW

### IndependentTW Parameters
TIML keyframes have additional information on every keyframe of the animation. This parameters or control values are used to perform easement and interpolation modifications, it's not fully understood how this operate and they are different for every interpolation type and property type. Some properties don't have value for the second parameter. The exporter will inform you if you are trying to set a value that isn't valid for the property type.

Additionally not all interpolation types are valid TIML Keyframes only support:
 * Constant
 * Linear
 * Quadratic
 * Cubic
 * Quartic
 * Exponential
 * Sinusoidal
 
And some property types don't accept all of the interpolation types.

### IndependentTW TIML Controller
To work in animating TIML properties a special object called the TIML Controller is created whenever you import a file with TIML Data on it, or you first set an action's asterisk type to TIML Action. The TIML Controller displays all of the properties tied to the Timeline Parameter of the current action, allowing one to animate them as one would any other blender property.

## FreeHK

### LMT Bone Functions
MHW Skeletons do not operate based on bone names, they operate based on bone functions. The Mod3 Importer Exporter and the Mod3 Toolbox simplify the modeller's workflow in handling this discrepancy with Blender's expectations from the modelling side. FreeHK similarly has tools for tying animations with skeletons both on the visual side (matching animation bone names to that of the skeleton with matching bone functions through "Update Names". And for ammending bone functions to match the one of the bone they are currently modifying "Update Bone Functions".

### LMT Auto-Error Fixing
If allowed (set to "fix") the exporter will attempt to fix errors which would otherwise stop the exporting process. The "Check for Export" button allows reading what fixes the exporter would attempt to perform, as well as document other possible solutions which require human input but might be better suited (results can be read on the Windows Console).

## FreeHK Graphs
### FreeHK Nodes
An LMT Animation consists of a list of entries, each with non-repeating IDs. Each LMT entry is made up of an LMT Action and a TIML Data Node. It's possible to set the entry id to -1 for it to be autocalculated but in most cases this isn't recommended, the animation ID determines what it's used for. Keep in mind that an LMT File node Entry Count is the number of entries including empty entries. Setting it to -1 will make it autocalculate the entry count, this is not recommended either, if the game calls an LMT file with an entry ID beyond it's range it will crash.

The tools in the node window affect all children nodes of the currently selected nodes on the currently open tree (children are nodes that connect to the left). This is useful for the rare cases one has multiple trees or multiple node setups open at the same time, or to only apply an operator to a number of selectetd actions.

### IndependentTW Nodes
A TIML Animation consists of a list of entries, each with non-repeating IDs. Each TIML entry is made up of a single TIML Data entry. A TIML Data entry consists of multiple TIML Action Entries which correspond to Blender Actions with an asterisk type of TIML Action.

### EFX Nodes
EFX Nodes are somewhat more complicated. An efx has a timeline entry for each main attribute. Because of the complexity of EFX files the process this entries are found might have some shortcomings. EFX Files consist of a list of entries, each with non-repeating ID. The entry's id is the index of the main attribute it modifies. Each EFX Entry consists of multiple TIML Data entries.

%### JSON Nodes
%JSON nodes allow exporting any FreeHK Node in JSON format. This are useful for debugging purposes and for legacy tools which allow manually injecting buffers into animation files. This nodes are considered pernicious to workflows however and their use is HIGHLY DISUADED. JSON Nodes should not serve any use for the regular user. Exporting them back is not feasible either. 

## Good Practices
### LMT Good Practices
#### Reference Frame
Ensure every track has a keyframe at time 0 as an interpolation reference frame. Ensure every track has a frame at time 1 since all MHW animations must have their real frame at time 1.

#### Basis Frame
Ensure the root transform has one frame past the action's frame count to be used as the basis frame.

#### LMT Synchronicity
Ensure that all transforms match in their frame timings. This is doable by using "Insert Keyframe" and avoiding "Insert Single Keyframe" when animating geometry properties (Scale, Rotation, Location).

#### LMT Full Channels
Ensure all transforms are made up of as many tracks as they are meant to (Quaternion rotation of 4 tracks and Scale, Rotation and Euler of 3 tracks). Similar to above, use "Insert Keyframe" instead of "Insert Single Keyframe". Avoid manually manipulating keyframe timing values. Otherwise use the "Synchronize Keyframes" button.

#### Explicit Encoding Types
When possible explicitly set a transforms encoding. Either maximize it, or evaluate if the loss of precision causes issues by exporting and reimporting the individual action.

#### Bone Function Setting
Try, when possible, to "Update Bone Functions" to ensure the animation visuals match the underlying metadata. This is particularly important if you aren't editing a prexisitng in-game actions.

#### Missing Bone Function Preservation
Avoid deleting tracks which don't have a bone in your skeleton, even if they might look irrelevant sometimes animations are used for multiple models. For example monster animations are used both on the main body but also on the severed tail, the missing bone functions on the main skeleton are the ones on the model of the severed tail.

### TIML Good Practices
#### Self Reference Avoidance
On TIML Graphs avoid linking a TIML Action to multiple TIML Data nodes. While the format DOES allow it, it might cause weird isssues and isn't present in base game files.

## Importer Options
### Mod3 Importer
When importing a model with a skeleton for use with animations, remember to set "Animation Armature" on the skeleton drop down, otherwise animations won't work on the meshes.

### LMT Importer
#### Clear Actions before Import
Deletes all actions on the scene before importing.

#### Use Selectetd Tree
Instead of creating a new node tree for the file it uses the prexisting one and adds the node setup at the bottom.

#### Collapse Tree Nodes
In thet node tree view minimizes all of the nodes to take the least amount of space.

#### Remove Buffer Type
Clears all of the encoding information so it's automatically recalculated on export (not recommended).

#### Filter Animation Range
Only import certain animation ID from the LMT file. Can be set as multiple ranges (10-20,33-35) imports animations (10,11,12,13,14,15,16,17,18,19,20,33,34,35).

##### Include Parents
Also force includes animation ids on which this nodes might have a dependency instead of creating a new instance for them. Recommended if importing by range to re-export.

##### Include Siblings
Also force includes animatiton ids which depend on the same parent as the indicated nodes (this includes children nodes). Recommended if importing by range to re-export.

#### Tether to Skeleton
Tether (with update) all of the actions to the selected skeleton upon import.

### TIML/EFX Importer
#### Estimate Remap
Automatically calculates the TIML remap properties based on the existing TIML properties. Recommended to keep it set.

## Export Settings
### Error Handling
Determines what to do with each type of error. Fix will attempt to remediate on export (not on Blender), Omit will simply ignore the entire entry where the error happens, Error will stop the export process before going into the next level if an error of this type occurrs.

### Descriptiveness
Determines if to show only the Error Code, Error Code and Blurb or Error Code, Blurb and Suggested Solutions.

### Filter Errors Output
Determines what level of errors to show. The level of an error is determined by the Error Handling settings.