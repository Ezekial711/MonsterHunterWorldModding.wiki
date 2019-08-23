_Before I get into this, I would like to thank Karbon for their extensive work in making the CTC and CCL templates for the 010 Editor. Without them, I would have never been able to get the jiggly rigs I make for my mods or even this wiki page. This page will also only be going over jigglebones for armor, NOT weapons. Though it is possible to do so, I have not made jiggly weapons and have been told they read a tad differently compared to armor. I also do not claim to be an expert on these matters so some things may be incomplete or untested._

_Infinity of thanks to Statyk for writing all of this as well. Not only did he help massively with the experimental research but he also was the one to compile it into this guide/docs._

This page assumes you already have [Blender 2.79](https://download.blender.org/release/Blender2.79/) and [Asterisk's .mod3 plugin](https://github.com/AsteriskAmpersand/Mod3-MHW-Importer). Things you will need:
* 010 Editor: https://www.sweetscape.com/010editor/
* Jigglebone CTC Template: https://github.com/zStatykz/MHW_CTC_Template
* Collision CCL Template: https://github.com/zStatykz/MHW_CCL_Template

### TABLE OF CONTENTS
1. [Understanding the .ctc Filetype](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/Jigglebone-Chains-(CTC)-and-Colliders-(CCL)#understanding-the-ctc-filetype)
2. [Understanding the .ccl Filetype](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/Jigglebone-Chains-(CTC)-and-Colliders-(CCL)#understanding-the-ccl-filetype)
3. [Determining jigglebones in Blender](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/Jigglebone-Chains-(CTC)-and-Colliders-(CCL)#determining-jigglebones-in-blender)
4. [Creating and Weighting Jigglebones in Blender](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/Jigglebone-Chains-(CTC)-and-Colliders-(CCL)#creating-and-weighting-jigglebones-in-blender)
5. [Editing the jiggle physics (.ctc)](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/Jigglebone-Chains-(CTC)-and-Colliders-(CCL)#editing-the-jiggle-physics-ctc)

   * [The Header](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/Jigglebone-Chains-(CTC)-and-Colliders-(CCL)#the-header)

   * [The Chain Definitions](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/Jigglebone-Chains-(CTC)-and-Colliders-(CCL)#the-chain-definitions)

   * [The Bones](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/Jigglebone-Chains-(CTC)-and-Colliders-(CCL)#the-bones)

6. [Editing the jiggle collision (.ccl)](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/Jigglebone-Chains-(CTC)-and-Colliders-(CCL)#editing-the-jiggle-collision-ccl)

   * [The Header](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/Jigglebone-Chains-(CTC)-and-Colliders-(CCL)#the-header-1)

   * [The Collision Capsule Definitions](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/Jigglebone-Chains-(CTC)-and-Colliders-(CCL)#the-collision-capsule-definitions)

7. [Video Aid](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/Jigglebone-Chains-(CTC)-and-Colliders-(CCL)#video-aid)

***
# Understanding the .ctc Filetype
The .ctc filetype is what contains information on how certain bones in the .mod3 react to physics. Some groundwork to keep in mind when working with jigglebones:
* These files ONLY contain the bones for physics and do not read the base skeleton in any way. Using bonefunctionIDs on the ctc that map to bones used by hardcoded animations may cause bizarre issues.
* Even if the armour doesn't have a .ctc file next to the mod3, you can simply create one and the game will read it properly.
* Physics bones usually have IDs in the ranges of 150-200 (50 bones). It's theoretically possible to have 255 bones in one ctc but the IDs will have to be unique. Try sticking to the 150-200 range for your own sanity.
* Not having enough bones in the .ctc, having more bones in the .ctc, or having the wrong chain length value will not cause the game to crash, so feel free to add one bone chain at a time as you make your own.
* The .ctc file only reads the bonefunctionID in the custom properties. The actual object name of the bone in Blender is only used for weight painting purposes.
* .Ctc files read the .ccl for collision. They ONLY read .ccl's from their part folder. For example, if you have a body model and want the physics to react to the legs, you need to add the leg collision to the body.ccl, NOT the leg.ccl.

***
# Understanding the .ccl Filetype
The .ccl filetype is what contains information on how jigglebone chains interact with parts of the character's body. This file's _true_ understanding is still "under construction" but there is enough known right now to get by. Here's some info:
* MHW uses the Havok engine for physics. While it would be normal to have colliders be capsules (and the structure _appears to be_), it seems as though .ctc files only interact with the spheres on the End Bone ID. You'll see these listed below. If you would like to experiment with this, please let us know of your discoveries in the MHW Modding Discord!
* .Ccls do not interact with .ccls from other armor parts. Overlapping in different files should not cause issues.

***
# Determining Jigglebones in Blender

Jigglebones in Blender are referenced by chains of empty objects, their child positions for orientation, and their boneFunction ID. In this screenshot, I've highlighted all the jigglebones on the female Hunter torso. It is entirely possible to make jigglebone chains from scratch but if you're doing so, I recommend adding a chain from an existing model. Some existing .ctcs have float limits that prevent them from going too far (like hair and capes) and that may be preferred compared to making them loose. That will be covered later in this page.

![](https://cdn.discordapp.com/attachments/611262616114823180/611263005220667393/ss_blender_1.jpg)

It is also recommended to only move empty bone objects but if you need to re-orient the way the bone objects are laid out, you will need to apply the change before exporting. In most cases, the chain doesn't even have to be exact, but that's all dependent on your project. Here's an example of the parent object on the cape being rotated and where to apply it.

![](https://cdn.discordapp.com/attachments/611262616114823180/611264027087339558/ss_blender_2.jpg)

For the rest of the page, I will be using screenshots and examples from mods I've created since I understand them the most.

***
# Creating and Weighting Jigglebones in Blender
In this example image, I've added jigglebones to Lucina's cape, dangling belt strap, sleeve cuffs, and collar by copy+pasting and repositioning chains from other models. That makes for 6 bone chains and a total of 15 bones. You MUST include the bone-end object even though it doesn't get weighted to the model. Jigglebones work on IK chains and if that chain length isn't specified later, it will break and react undesirably.

![](https://cdn.discordapp.com/attachments/611262616114823180/611270325870657576/ss_blender_3.jpg)

Now that you have your jigglebone chains in place, you need to parent them to a bone on the body rig (typically between boneFunction IDs 0-100) so that they have something to follow. To do this, select the jigglebone parent, THEN hold Shift and select the body bone. The jigglebone selection will now be highlighted blue and the body bone highlighted white. Now press Ctrl+P and select **Object (Keep Transform)**. You will then see a relationship line going from one to the other. Alt+P is used to unparent selected objects.

![](https://cdn.discordapp.com/attachments/611262616114823180/611273083809955870/ss_blender_4.jpg)

Here comes the fun part, weight painting! Thankfully jigglebone weighting can mostly be done by using the gradient tool rather than normal painting. However, the gradient tool is based on screen position and will weight everything in the selected model. If possible, separate mesh parts that you don't want affected into another model by selecting the mesh in Edit Mode (Tab) and separating it with the P key. Alternatively, you can use the ["Paint Selected Faces"](https://blender.stackexchange.com/questions/31160/is-it-possible-to-paint-only-on-selected-vertices-in-vertex-paint) feature to restrict the painting area. For Lucina's torso, I've separated the belt dangle and cape into their own model. Some things to keep in mind:

* Weight Paint Mode can be swapped with Object Mode by using Ctrl+Tab.

![](https://cdn.discordapp.com/attachments/611262616114823180/611277416693760050/unknown.png)

* It might be helpful to enable **Show Zero Weights** while in Weight Paint Mode. This makes unassigned vertexes black in the viewport so you know you don't have stray weights.

![](https://cdn.discordapp.com/attachments/611262616114823180/611277712534798367/unknown.png)

* The gradient tool in Weight Paint Mode has a button to use it but it's much easier to hold Alt and click-drag in the direction you want the gradient to go. Use keypad numbers to change the camera to a front or side view as needed. Here the gradient is set to mix and a weight value of 1.0.

![](https://cdn.discordapp.com/attachments/611262616114823180/611282917070471190/ss_blender_5.jpg) ![](https://cdn.discordapp.com/attachments/611262616114823180/611283426032746516/ss_blender_6.jpg)

* The tool makes use of the brush settings so you can even subtract via gradient or give it a certain level. Here I subtracted with a weight value of 0.8. This'll remove anything below that value and bring high level weights down to a maximum level of 0.2.

 ![](https://cdn.discordapp.com/attachments/611262616114823180/611282939606728742/ss_blender_7.jpg) ![](https://cdn.discordapp.com/attachments/611262616114823180/611284384909230306/ss_blender_8.jpg)

Now that we know how to use the weight gradient tool, let's make a smooth transition between bones. Start by going into Edit Mode and selecting all vertexes in the mesh we want to weight. Go to the Vertex Group list and assign them to the body bone you childed the jigglebone chain to. In this case, the entire cape is assigned to Bone.003, the torso bone. Once they are selected, click the locks next to any existing vertex groups so they keep their values throughout the process.

![](https://cdn.discordapp.com/attachments/611262616114823180/611287735164207105/ss_blender_9.jpg)

After the model now has a base to weight from, follow these steps:
1. Add a vertex group with the name of the first bone object in the chain.
2. Now create a _1.0, Mix_ gradient from the bone after the child of the bone you're weighting for up to the point above it where a parent bone _would_ be. The thing you're looking for is having the green range in between the active bone and its child bone. 
3. Once you have the gradient on, you may want to subtract from the parent at the top so the existing weights on Bone.003 here aren't too affected. _Again, this is only necessary for the parent bone!_
4. Now you need to go to the Weight Tools section under the brush settings and select **Normalize All** while the jigglebone weight is still selected. This will remove the weights from everything else as needed
5. Repeat this process down the chain EXCEPT for the end bone. Each bone should have a nice green or greenish-yellow gradient split between the different bones.

![](https://cdn.discordapp.com/attachments/611262616114823180/611306188797247624/ss_blender_10.jpg)

6. Once you've filled in all the jigglebone weights, go into the Weight Tools list again and use the **Clean** function with a value of 0.001 to get rid of all zero/low weights that might be leftover. Press **Normalize All** again to polish up the vertex groups. It may also help to use **Limit Total** with a value of 4. Weights get wonky when there are more than 4 weights on a vertex. Chances are the results will return with 0 changes if you did this right.

![](https://cdn.discordapp.com/attachments/611262616114823180/611311172448419841/ss_blender_11.jpg)

Here are some good guidelines that help visually explain the measuring tips:

![](https://cdn.discordapp.com/attachments/606537336439832605/606542566757892117/weight_gradient.png)

![](https://cdn.discordapp.com/attachments/606537336439832605/606542671410102282/weight_gradient_end.png)

By having this extended gradient, each bone gets a piece of another bone's nearby vertexes, making WAY more smooth. Here's a comparison shot of a shorter gradient between bones:

![](https://cdn.discordapp.com/attachments/611262616114823180/611307875402514442/thar_hairfix.gif)

Repeat as needed for all the things you want rigged and don't forget to **Clean + Normalize All** along the way! Now that the chains are in place and weighted to the mesh and the model exports successfully, it's time to start adding physics!

***
# Editing the Jiggle Physics (.ctc) 
Now that the model is exported with the jigglebone chains in place, each with their own unique IDs, and weighted, it's time to give them actual physics! Let's start by giving an overview of each section. 
### The Header
The header is what sets up the Chain Definitions and Bones in the rest of the file and how they behave. In the template, the most important parts have a unique color over the hex.

![](https://cdn.discordapp.com/attachments/611262616114823180/613813561658966046/ctc_header.jpg)

* **Update Ticks:** This is always set to 0.16666 (1/60)! This means the physics update 60 times per second. If you were to change this to something like 1.0, the physics would update once every second and look pretty silly.
* **Number of Bone Chains:** This parameter tells the .ctc how many jigglebone chains exist in the .mod3. Remember when I said Lucina's body model had 6 chains? That's what goes here.
* **Number of Bones:** How many bones in total exist in the chains, INCLUDING the unweighted end bones. Lucina's body model had 15, which you can also see in the above screenshot.
* **Pose Snapping:** Retention of the initial pose. Unless you're doing something unnatural, keep this at 1.0.
* **Spring/Damping:** This affects all chains in the .ctc, so be mindful. A value of 0.0 will make the chains behave like gelatin. A value of 1.0 will make the chain move gently and never bounce. Hair usually sits around 0.6 so you can imagine how slowly it'll fall at 1.0. [Here's an example of hair with this set to 0.0.](https://cdn.discordapp.com/attachments/611262616114823180/613819491335536650/ctc_spring.gif)
* **Reaction Speed:** Sensitivity to movement. This does NOT include wind. [Here's an example of hair with this set to 20.0](https://cdn.discordapp.com/attachments/611262616114823180/613819810752626688/ctc_speed.gif)
* **Gravity Multiplier:** This is NOT the gravity parameter for jigglebone chains. It's merely a global "power" for the gravity value found in the Chain Definitions. By default this is 1.0, but can be negative to make things go up/reverse. [By setting it to 0.0 along with the Chain Definition gravity and Wind Multipliers, we can get zero-g effects!](https://cdn.discordapp.com/attachments/611262616114823180/613820066659565728/ctc_nograv_nowind.gif)
* **Wind Multiplier (Mid):** Power of medium-level winds. A value of 0.0 will disable this tier of wind, only allowing the other two multipliers to move the chain. Negative values will push the chain in the opposite direction.
* **Wind Multiplier (Low):** Power of weak winds. A value of 0.0 will disable this tier of wind, only allowing the other two multipliers to move the chain. Negative values will push the chain in the opposite direction.
* **Wind Multiplier (High):** Power of strong winds. A value of 0.0 will disable this tier of wind, only allowing the other two multipliers to move the chain. Negative values will push the chain in the opposite direction.

### The Chain Definitions
The Chain Definitions are the blocks of hex that tell the bones below how to behave. Most of the tweaking is done in here. _The order of Chain Definitions and Bones determines which chain will affect which bones. In the screenshot below, Chain Definition[1] here is the second batch of bones, the belt dangle._

![](https://cdn.discordapp.com/attachments/611262616114823180/613823193324716095/ctc_chaindef.jpg)

* **Chain Length:** The number of bones that are in the chain. If this is not the correct number, it will break the IK and your chain will either not move or react undesirably.
* **Collision:** Determines if the chain can collide with shapes in the .ccl. _0 = disabled, 4 = Enabled._
* **Weightiness:** Hard to tell what this actually does. Keep it at 7.0
* **X Axis Gravity:** 10 = 1m/s^2. Left and right gravity. Typically 0.0.
* **Y Axis Gravity:** 10 = 1m/s^2. Up and down gravity. -981 for normal gravity.
* **Z Axis Gravity:** 10 = 1m/s^2. Forward and backward gravity. Typically 0.0.
* **X Inertia:** _(Potentially unrelated to inertia according to a Havok Engine PDF. [Needs more info/testing.](https://cgl.ethz.ch/teaching/former/seminar02/papers/Havok_Overview.pdf))_ Usually a very low number.
* **Y Inertia:** _(Potentially unrelated to inertia according to a Havok Engine PDF. [I believe this value is a cone of motion for the chain](https://cdn.discordapp.com/attachments/505920784716398622/609917732452040716/unknown.png))_ This value determines the level of movement the chain has overall. Capes and hair tend to sit around 0.8.
* **Z Inertia:** _(Potentially unrelated to inertia according to a Havok Engine PDF. [Needs more info/testing.](https://cgl.ethz.ch/teaching/former/seminar02/papers/Havok_Overview.pdf))_ Usually the lowest number. I believe this value also determines the "spring" but in reverse to the header value. A higher number snaps the chain back in place faster.
* **Wind Multiplier:** The level of strength that wind has over this specific jigglebone chain.

### The Bones
These are the blocks of hex for the actual bones. Like I said in the Chain Definitions section, these need to be in the proper order alongside them. Bones with a value of 1 on the "Parent" parameter tell the .ctc when a new chain definition starts. I haven't tested it but it may be possible to have jiggle chains attached to jiggle chains with proper parenting.

![](https://cdn.discordapp.com/attachments/611262616114823180/613837320424259636/ctc_bones.jpg)

* **Limit Floats:** These values are used to stop a bone from rotating too far and are based on radians. A value of 0.8 (~45°) prevents the bone from moving any further than that angle and has authority over the "cone of motion" given in the Chain Definition. A value of 0 will disable limitation and let the chain move wherever it pleases. These parameters can be helpful for preventing clipping or overall ridiculous motions. However, it is still a bit misunderstood and needs more testing. One recommendation would be to copy the limits from an existing .ctc with a similar angle and range of motion. Another recommendation, and like I did in the example of Lucina's belt dangle, is to disable all limits and use the .ccl to restrict clipping.
* **Is Parent of a chain:** An integer of 1 tells the .ctc this is the start of a new chain definition. This bone and the ones following with 0 are a chain and are accounted for in the Chain Length parameter. In the above screenshot, I am showing the three bones in Lucina's belt dangle, aka Chain Definition[1].
* **Bone Function ID:** This is the value given to a bone in the .mod3 custom properties. Double and triple-check these when your results aren't working!

***
# Editing the Jiggle Collision (.ccl)
This file is still pretty unexplored and should be able to contain different shapes. In general, these appear to house capsules. Yet despite that, only the End Sphere Definition generates collision. In testing, the Start Bone Definition did not appear to affect jigglebone chains. 

### The Header
This one is really small. As of writing this, only one thing in the header is known to be worth changing.

![](https://cdn.discordapp.com/attachments/611262616114823180/613848249119277086/ccl_header.jpg)

* **Number of Collision Volumes:** As it's titled, this tells the .ccl how many colliders are in the file. Adjust this accordingly!

### The Collision Capsule Definitions
These are the actual colliders. There are potentially ways to get shapes other than capsule spheres but _how_ is unknown to me.

![](https://cdn.discordapp.com/attachments/611262616114823180/613849310039375921/ccl_collider.jpg)

* **Start Position Bone ID:** This refers to the boneFunction ID of a bone object in the base skeleton. In this image's case, 14 is the left thigh bone. _Do not assign these to jigglebone IDs._
* **End Position Bone ID:** This refers to the boneFunction ID of a bone object in the base skeleton. In this image's case, 15 is the left calf (knee) bone. _Do not assign these to jigglebone IDs_
* **X offset:** A position offset from the Bone ID relevant to Blender units. In this, positive is left, negative is right.
* **Y offset:** A position offset from the Bone ID relevant to Blender units. In this, positive is up, negative is down.
* **Z offset:** A position offset from the Bone ID relevant to Blender units. In this, positive is forward, negative is backward.
* **Radius:** This determines the size of the sphere. I still haven't been able to get a proper relevance to Blender scale. May require trial-and-error.

Here is a visual representation of how the ccl _should_ show up in-game since they are always invisible:

![](https://cdn.discordapp.com/attachments/611262616114823180/613846668240093208/ccl_representation_1.jpg)

If I were to simply change the Z offset of the End Bone sphere, I can move it into the shoe flap bone and cause it to move forward:

![](https://cdn.discordapp.com/attachments/611262616114823180/613846695914110996/ccl_representation_2.jpg)

***

# Video Aid
If none of that was enough to help you understand, these youtube videos could help clear things up!
* [Making a hair rig from scratch](https://www.youtube.com/watch?v=SxqHzEn3M8Q)
* [Adding breast physics to a model using the Deviljho chest jigglebones](https://www.youtube.com/watch?v=fSTgTwnNaSY)