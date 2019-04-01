The following code will produce a pseudo skeleton that allows posing the mesh. This skeleton will not be exported back, so changes on it are not reflected back to the Empty Tree. This means that it's HIGHLY RECOMMENDED to reset the skeleton to rest pose after changes so that meshes do not improperly deform (Spacebar > Clear Pose).  

This code is ran on the python console and can be copy-pasted directly:  

![](https://cdn.discordapp.com/attachments/521438182311460879/562351747977314315/unknown.png)

```  
MACHINE_EPSILON = 2**-12
	
def emptyToSkeleton(empty, armature):
	children = []
	for child in empty.children:
		ix = int(child.name.replace("Bone.",""))
		blenderBone = armature.edit_bones.new("TBone.%03d"%ix)
		blenderBone.head = Vector([empty.matrix_world[i][3] for i in range(3)])
		blenderBone.tail = Vector([child.matrix_world[i][3] for i in range(3)])
		if (blenderBone.tail - blenderBone.head).magnitude<MACHINE_EPSILON:
			blenderBone.head = blenderBone.head - Vector((0,0,MACHINE_EPSILON))
		for sonBone in emptyToSkeleton(child, armature):
			sonBone.parent = blenderBone
		children.append(blenderBone)
		for property in empty.keys():
			blenderBone[property]=empty[property]
	return children
	
def posedSkeletonToEmpty(bone, root):
	ix = int(bone.name.replace("TBone.",""))
	empty = bpy.data.objects.new("EBone.%03d"%ix, None )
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