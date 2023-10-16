## Quick Overview
The angular transformation on the ctc is actually setting the plane on which the rotations will happen (XY of the final coordinate system), however the vector formed by the mod3 skeleton determines the point that the rotating system tracks. If the point isn't on the plane however, the system will be tracking  on one additional axis. it's hard to explain but if you only apply the rotation on the ctc without editing the mod3 it's very easy to tell what's happening if you know this in advance.

In this sense one simply has to set the x basis vector of the ctc node to point to the next bone in the chain, it rotates around the z basis vector of the ctc node orientation, and you give it a range by rotating it around different values of the z

## Tutorial
Start with a 2 bone chain where the child is above the parent on the Z axis and matches on the other two dimensions

[![Image 1](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Axial-Limitation-Tracking-Constraint/image_1.png?raw=true)]

Start with the two node chain where the base node has the -90,YY,90 transform (YY defines the angular limits of the rotation around our axis, values of 0 and 180 make it so it can only rotate in one direction (clockwise or anticlockwise), 90 means it can do a full turn in either direction, values around 45 are recommended to avoid some degenerate behavior though, 90° can have issues reorienting itself at times.

[![Image 2](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Axial-Limitation-Tracking-Constraint/image_2.png?raw=true)]

Translate (it's important to TRANSLATE, **NOT ROTATE** the parent, TRANSLATE the children instead) the child bone such that it aligns with the axis of rotation.

[![Image 3](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Axial-Limitation-Tracking-Constraint/image_3.png?raw=true)]  

Notice how the parent is still in an untransformed coordinate basis

[![Image 4](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Axial-Limitation-Tracking-Constraint/image_4.png?raw=true)]  
[![Image 5](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Axial-Limitation-Tracking-Constraint/image_5.png?raw=true)]  
[![Image 6](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Axial-Limitation-Tracking-Constraint/image_6.png?raw=true)]  

Identify a rotation such that it transform the vertical children setup into this new setup.

[![Image 7](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Axial-Limitation-Tracking-Constraint/image_7.png?raw=true)]

In this cause it's a 90° rotation on the Y axis. HOWEVER don't save the mod3 like this we just want the value we'll revert it We just want to identify 
 which is the equivalent Angular transform that corresponds to our previous translation  
[![Image 8](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Axial-Limitation-Tracking-Constraint/image_8.png?raw=true)]  
[![Image 9](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Axial-Limitation-Tracking-Constraint/image_9.png?raw=true)]  
We revert the MOD3 to just be a translation but on the CTC  
[![Image 10](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/Axial-Limitation-Tracking-Constraint/image_10.png?raw=true)]  
We apply this transformation.  
We can get the final rotation matrix we'll be using on the ctc by running this command while selecting the rotated frame:  

`
bpy.context.active_object.matrix_world
`  

In our example we'd get this (the rotation matrix for the 90 degree rotation on the Y axis)  

```
>>> bpy.context.active_object.matrix_world
Matrix(((0, -1, 0, 0),
        (1, 0, 0, 0.19413000345230103),
        (0, 0, 1, 51.91337966918945),
        (0, 0, 0, 1)))
```
We ignore the translation component (the last column) leaving us with  

```
Matrix(((0, -1, 0, 0),
        (1, 0, 0, 0),
        (0, 0, 1, 0),
        (0, 0, 0, 1)))
```   

Remember in the ctc it's defined by columns so in this case it'd be [[0,1,0,0],  [1,0,0,0],  [0,0,1,0],  [0,0,0,1]], alternatively, using this code:   

```
import struct

def serializeMatrix(m):
    m = m.copy()
    m[0][3] = 0
    m[1][3] = 0
    m[2][3] = 0
    b = struct.pack("ffffffffffffffff", *[m[i][j] for j in range(4) for i in range(4)])
    print(''.join(map(lambda x: "%02x"%x,b)))
    
sm = lambda : serializeMatrix(bpy.context.active_object.matrix_world)
```

and calling 
    
`
sm()
`  

we get  

```
>>> sm()
6e21a2330400803f0000000000000000040080bf6e21a233000000000000000000000000000000000000803f000000000000000000000000000000000000803f
```

and can just copy paste that directly to the ctc to the node's transform matrix.

Developments within the CTC toolbox allow this process to be helped along with GUI operations, this considerably simplify the above process. This operations are the alignment and projective alignment operators on the ctc frames.

