## General
Spawning objects and NPCs is controlled in `.sobj` (rSetObject) files. 

A single `.sobj` file can contain multiple objects to spawn and is not exclusive to one spawn type (see below). `.sobj` files can be referenced in `.sobjl` (rSetObjectList).

## File format analysis
### rSetObjectList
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

### rSetObject
```
typedef struct {
    uint32 magic;
    uint32 unk1; // Always 0xA0
    uint64 unk2;
    uint64 entryCount;
} Header;
```

#### cVillageNpcSetter
```
typedef struct {
    byte unk1<bgcolor=0x00a5ff>;
    char spawnType[0x12]<bgcolor=0xa7db5f>;;
    uint32 unk2<bgcolor=0x00a5ff>;           // Alway 0x04?

    float coordX<bgcolor=0xa7db5f>;
    float coordY<bgcolor=0xa7db5f>;
    float coordZ<bgcolor=0xa7db5f>;

    float rotationY<bgcolor=0xa7db5f>;
    float rotationX<bgcolor=0xa7db5f>;
    uint32 unk3<bgcolor=0x00a5ff>;

    float scaleX<bgcolor=0xa7db5f>;
    float scaleY<bgcolor=0xa7db5f>;
    float scaleZ<bgcolor=0xa7db5f>;

    byte unk4[0xF]<bgcolor=0x00a5ff>;
    uint32 unk5<bgcolor=0x00a5ff>;            // Always 0x04?
    char objectName[0x11]<bgcolor=0xa7db5f>;
    byte unk6[0x40]<bgcolor=0x00a5ff>;        // Always 0xCD only?
    byte unk7;

    uint32 objectId<bgcolor=0xa7db5f>;        // determines model & function
    uint32 animationId<bgcolor=0xa7db5f>;
    uint32 unk8<bgcolor=0x00a5ff>;            // Usually matches objectId
} cVillageNpcSetter;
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