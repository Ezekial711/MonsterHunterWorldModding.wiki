The following script will convert the listed weight groups on each selected mesh into a weight group that has the Bone Function ID provided by the mapping. A Bone Function ID list for armours can be found further below and was compiled by Karbon. Script thanks to AsteriskAmpersand.  

Modify the namelist variable to include the weight group names from your model and the function id they should be mapped to.

```python
import bpy

def weightMod(object, mhwGroup, sourceGroup):
     name = "%s - %s"%(mhwGroup,sourceGroup)
     #"Bone."+str(int(mod.name.split(".")[1])+7)+".000"
     m = object.modifiers.new(name = name, type = "VERTEX_WEIGHT_MIX")
     if mhwGroup not in object.vertex_groups:
        object.vertex_groups.new(mhwGroup)
     m.vertex_group_a = mhwGroup
     m.vertex_group_b = sourceGroup
     m.mix_mode = "ADD"
     m.mix_set = "OR"
     
name_list = {
"Head Head":4,
"Body Extra Spine2":4
}

emptyNames = {}
for obj in [sel for sel in C.scene.objects if sel.type == "EMPTY"]:
    if "boneFunction" in obj:
        emptyNames[obj["boneFunction"]] = obj.name

for obj in [sel for sel in C.scene.objects if sel.type == "MESH"]:
    v_groups = obj.vertex_groups
    for n in name_list:
        if n in v_groups and name_list[n] in emptyNames:
            weightMod(obj, emptyNames[name_list[n]], v_groups[n].name)
```
# Bone Function ID Listing for Ciri

|ID | MAP |
|---|-------------------------|
|000|Root/No Weight|
|001 | Belly|
|002 | Chest|
|003 | Neck|
|004 | Jaw|
|005 | L Clavicle|
|006 | L Upperarm Twist|
|007 | L Forearm|
|008 | L Hand|
|009 | R Clavicle|
|010 | R Upperarm Twist|
|011 | R Forearm|
|012 | R Hand|
|013 | Pelvis|
|014 | L Thigh|
|015 | L Calf|
|016 | L Foot|
|017 | L Toe|
|018 | R Thigh|
|019 | R Calf|
|020 | R Foot|
|021 | R Toe|
|030 | L Hand Attachment|
|031 | L Thumb 1|
|032 | L Thumb 2|
|033 | L Thumb 3|
|034 | L Index 1|
|035 | L Index 2|
|036 | L Index 3|
|037 | L Middle 1|
|038 | L Middle 2|
|039 | L Middle 3|
|040 | L Knuckle Last 2|
|041 | L Ring 1|
|042 | L Ring 2|
|043 | L Ring 3|
|044 | L Pinky 1|
|045 | L Pinky 2|
|046 | L Pinky 3|
|047 | R Hand Attachment|
|048 | R Thumb 1|
|049 | R Thumb 2|
|050 | R Thumb 3|
|051 | R Index 1|
|052 | R Index 2|
|053 | R Index 3|
|054 | R Middle 1|
|055 | R Middle 2|
|056 | R Middle 3|
|057 | R Knuckle Last 2|
|058 | R Ring 1|
|059 | R Ring 2|
|060 | R Ring 3|
|061 | R Pinky 1|
|062 | R Pinky 2|
|063 | R Pinky 3|
|064 | Front Left Skirt|
|065 | ??|
|066 | Back Left Skirt|
|067 | Front Right Skirt|
|068 | ??|
|069 | Back Right Skirt|
|070 | L Shoulder Low|
|071 | L Elbow|
|072 | R Shoulder Low|
|073 | R Elbow|
|074 | L Glute|
|075 | L Knee|
|076 | R Glute|
|077 | R Knee|
|080 | L UpperArm|
|081 | L Forearm Twist|
|082 | R Upperarm|
|083 | R Forearm Twist|
|084 | L Foot Attachment|
|085 | R Foot Attachment|
|100 | Scoutfly Bone|
|101 | Slinger Track|
|102 | Slinger T|
|103 | Slinger R|
|104 | Slinger L|
|150 | Physics Bone 1|
|151-198 | Physics Bone 2-49|
|199 | Physics Bone 50|
|247 | Hip Attachment 5|
|248 | Hip Attachment 6|
|249 | Hip Attachment 7|
|250 | Hip Attachment 8|
|251 | Hip Attachment 9|
|252 | Hip Attachment 10|
|253 | Hip Attachment 11|
|254 | Back Attachment 1|

For example, let's say I want to convert "Head Head" and "Body Extra Spine2" to a single group, and I want it to be the one used by the Head (bone function 04)

![](https://cdn.discordapp.com/attachments/505920784716398622/620112951931699210/unknown.png)

```python
name_list = {
"Head Head":4,
"Body Extra Spine2":4
}
```

You need to have a world skeleton already present. The script will look on the skeleton what bone has the boneFunctionID of 4 and will rename the two groups above to the bone that has that function ID (in this case it was Bone.002). It does that by creating the WeightMixModifiers.

![](https://cdn.discordapp.com/attachments/505920784716398622/620112969568878603/unknown.png)
![](https://cdn.discordapp.com/attachments/505920784716398622/620113038997061633/unknown.png)