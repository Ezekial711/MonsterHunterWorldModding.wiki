## General
Spawning objects and NPCs is controlled in `.sobj` (rSetObject) files. 

A single `.sobj` file can contain multiple objects to spawn and is not exclusive to one spawn type (see below). `.sobj` files can be referenced in `.sobjl` (rSetObjectList).

## rSetObjectList
```
typedef struct {
    uint32 magic;
    uint32 referenceCount;
} Header;

typedef struct {
    uint32 unk1;
    uint32 unk2;
    // rSetObject -> set expectation of .sobj extension
    char referenceType[11];
    // path to .sobj file without extension relative to nativePC
    char referencePath[variableLength];
} Entry;
```

## Spawn types
There are many more spawn types, hence only those explored will be listed below.

|Descriptor|Use|
|:---|:---|
|cAssetBasicSetObject|Interactive objects|
|cSetAnimalArea|Wildlife|
|cVillageNpcSetter|Village NPCs|

## Example
Depending on the extent of your modification, it is advised to create a new `.sobj` and reference it in the correct `.sobjl`.