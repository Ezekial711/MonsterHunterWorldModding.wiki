## Vertex Structure
Within the mod3 each meshpart has a different blocktype which determines the binary structure of the vertices. In Monster Hunter World in particular there are 14 vertex buffer types. For the most part the Vertex Buffer Name is descriptive enough of the properties the type has on top of of the usual geometry header.

**Vertex Types**

| Blocktype Hash | Vertex Buffer Name | Weight Type |
| ------------- | ----------------- | ------------------- |
|a756f2f9|IANonSkin1UV|None|
|a5104ca0|IANonSkin2UV|None|
|c3ac03a1|IANonSkin3UVColor|None|
|c9690ab8|IANonSkin4UVColor|None|
|818904dc|IANonSkin1UVColor|None|
|f06033f|IANonSkin2UVColor|None|
|f637401c|IASkin4wt1UV|3x10bit Weights + ComplementWeight|
|f471fe45|IASkin4wt2UV|3x10bit Weights + ComplementWeight|
|3c730760|IASkin4wt1UVColor|3x10bit Weights + ComplementWeight|
|b2fc0083|IASkin4wt2UVColor|3x10bit Weights + ComplementWeight|
|81f58067|IASkin8wt1UV|3x10bit Weights + 4x8bit Weights + ComplementWeight|
|83b33e3e|IASkin8wt2UV|3x10bit Weights + 4x8bit Weights + ComplementWeight|
|366995a7|IASkin8wt1UVColor|3x10bit Weights + 4x8bit Weights + ComplementWeight|
|b8e69244|IASkin8wt2UVColor|3x10bit Weights + 4x8bit Weights + ComplementWeight|

**Component Types**
When present components occur in the order listed here.

| Property | C Type |
| ------------- | ----------------- |
|Geometry||
|Position|float[3]|
|Normal|byte[4]|
|Tangent|byte[4]|
|UV|halffloat[2]|
|Weights||
|3x10bitWeights|UInt32|
|4x8bitWeights|UInt32|
|BoneIDs||
|BoneIDs(4 Weight)|UByte[4]|
|BoneIDs(8 Weight)|UByte[8]|
|Extra||
|Colour|ubyte[4]|

## Weight Abnormalities

### Weight Pseudo Structure
While the weight is stored as a UInt32 according to the shader, the underlying structure is more complex. 3x10bit Weights are 3 10bit unsigned values that have to be normalized by dividing by 2^9-1. 4x8bit Weights are 4 8bit unsigned values that have to be normalized by dividing by 2^7-1. The "remaining" weight for n=4 and n=8 is 1-sum(weight[i] for i in [0,n-1)). This "weight" can be negative.  
  
For each weight there's a corresponding bone id. A vertex can have repeated bone ids. In this cases it appears that the way animations operate is by adding them up but this is not confirmed through reverse engineering of code but simply model experimentation. Additionally negative weights animate as such and are used by some of the game models.

The astute reader might notice that there's 2 "unused" bits on the 3x10bit Weights. Of the game's 5002 models, 2 models have non-null bits on this 2 bits: a Xeno'Jiiva model that's not the monster's model but a stage asset and Zorah Magadaros Carapace which corresponds to map geometry.

This "split" structure of weights means that importing it to a 3d modelling program (and exporting) results in loss of data unless "non-traditional" structures are used for the import/export process.