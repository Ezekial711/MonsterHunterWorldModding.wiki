The following code will produce a pseudo skeleton that allows posing the mesh. This skeleton will not be exported back, so changes on it are not reflected back to the Empty Tree. This means that it's HIGHLY RECOMMENDED to reset the skeleton to rest pose after changes so that meshes do not improperly deform (Spacebar > Clear Pose).  

This code is ran on the python console and can be copy-pasted directly:  

![](https://cdn.discordapp.com/attachments/521438182311460879/562351747977314315/unknown.png)

```  
MACHINE_EPSILON = 2**-12
	
def emptyToSkeleton(armature, obj, parent_bone = None):
    bone = armature.edit_bones.new(obj.name)
    bone.head = [0, 0, 0]
    bone.tail = [0, 1, 0]
    if parent_bone:
        bone.matrix = parent_bone.matrix * obj.matrix_local
    if (bone.head - bone.tail).magnitude < MACHINE_EPSILON:
        bone.head -= [0, 0, MACHINE_EPSILON]
    for child in obj.children:
        nbone = objects_to_skeleton(armature, child, bone)
        nbone.parent = bone
    for custom_property in obj.keys():
        bone[custom_property] = obj[custom_property]
    return bone
	
def posedSkeletonToEmpty(bone, root):
	ix = int(bone.name.replace("Bone.",""))
	empty = bpy.data.objects.new("Bone.%03d"%ix, None )
	bpy.context.scene.objects.link( empty )
	empty.parent = root
	#empty.matrix_local = bone.matrix
	if "IK" in bone.keys():
		empty.location = bone.tail-bone.head if bone["IK"] else Vector((0,0,0))
	for property in bone.keys():
		empty[property]= bone[property]
	for child in bone.children:
		posedSkeletonToEmpty(child, empty)
		
		
		
fakeArmature = list(sorted([object for object in bpy.context.scene.objects if object.type == "EMPTY"],key=lambda x: int(x.name.replace('Bone.','')) if "Armature" not in x.name else -1))
	
bpy.ops.object.select_all(action='DESELECT')
blenderArmature = bpy.data.armatures.new('%s Armature'%"Test")
arm_ob = bpy.data.objects.new('%s Armature'%"Test", blenderArmature)
bpy.context.scene.objects.link(arm_ob)
bpy.context.scene.update()
arm_ob.select = True
arm_ob.show_x_ray = True
bpy.context.scene.objects.active = arm_ob

blenderArmature.draw_type = 'STICK'
bpy.ops.object.mode_set(mode='EDIT')
emptyToSkeleton(fakeArmature[0], blenderArmature)
bpy.ops.object.editmode_toggle()
	
	
bpy.ops.object.mode_set(mode='EDIT')
trueArmature = list(sorted(list(next((object for object in bpy.context.scene.objects if object.type == "ARMATURE")).data.edit_bones),key = lambda x: int(x.name.replace('TBone.','')) if x.name != "TBone.255" else -1))

for mesh in [object for object in bpy.context.scene.objects if object.type == "MESH"]:
	m = mesh.modifiers.new(name = "Fake Armature", type="ARMATURE")
	m.object = arm_ob
```