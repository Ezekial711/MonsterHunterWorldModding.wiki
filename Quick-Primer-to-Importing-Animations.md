![](https://cdn.discordapp.com/attachments/521438182311460879/875109897333788712/TinyLogo.fw.png)

## Quick Primer to Importing Animations:

### Rest pose needs to be T-Posed
If your animation skeleton is in A-Pose or anything else make a copy of it, take it to a T-Pose, do not apply the T-Pose as rest pose yet. Be careful about playing the animation while T-Posing it becuase it will undo all of your efforts.

Have the Non-T-Pose skeleton be the animation you are porting, and have an empty animation for the T-Pose Skeleton and let it be the currently active animation. Use the following script:

```
import bpy
import sys

# add constrains and link them with source bones
def add_constraints(source,target):
    #global target, source    
    target_ob = bpy.data.objects[target]    
    for bone in target_ob.pose.bones:
        #sel_bone=target_ob.data.bones[bone.name]
        #sel_bone.select=True
        #print(bone.name)
        #bpy.context.object.data.bones.active=sel_bone
        #trans_bone = bpy.context.object.pose.bones[bone.name]
        if bpy.context.object.data.bones.active:
            if bone.constraints.find('Copy Transforms') == -1:
                if bpy.data.objects[source].pose.bones.get(bone.name) is not None:
                    try:
                        c = bone.constraints.new(type = "COPY_TRANSFORMS")
                        c.target = bpy.data.objects[source]
                        c.subtarget = bone.name
                    except:
                        print("Couldn't Add Constraint to Bone %s"%bone.name)

source = "NameOfSourcePose"
target = "NameOfTargetPose"
add_constraints(source, target)
```
In Pose Mode go to menu Pose > Animation > Bake Action

```
Check: Visual Keying
Check: Clear Constraints
Bake Data: Pose
OK
```
## Generating the Guide Bones

In edit mode hide all of the bones that you aren't going to need in the MHW armature. You'll need to generate "guide bones" for the MHW armature bones to follow. This script generates them by adding them with a "P" in front.
```
from mathutils import Vector

boneDisplacement = Vector((0,1,0))

bpy.ops.object.mode_set(mode='EDIT', toggle=False)
obArm = bpy.context.active_object #get the armature object
additions = []
for bone in obArm.data.edit_bones:
	if bone.hide == False:
		head = bone.head
		additions.append(("P"+bone.name,head,bone))
```

## Use Constraints to transfer the animation to the MHW Armature
Then you can use bone constraints to have the MHW armature follow the guide bones (Rotation ideally, Translation for the Root and Bone Function 0).

For LMT Export it's recommended to run the following operators:
Global Enable FCurves
Synchronize FCurves
Complete Channels
Update Bone Functions
