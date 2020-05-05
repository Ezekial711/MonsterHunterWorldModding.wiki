![](https://cdn.discordapp.com/attachments/611262616114823180/683226367848087553/unknown.png)

# Summary
.EVWP can manage a bunch of weapon parameters such as:
- Personal room weapon rack position, rotation, and scale.
- Smithy conveyor belt position, rotation, and scale (appears at the end of the crafting cutscene).
- Sheathed position, rotation, and scale.
- Pendant position, rotation, and scale.
- Secondary Bone Function (used for things like bow folding)
- Global EFX setting.
- Various flags (such as whether the pendant is on the sheath or sword of a Long Sword)

# Download
- [Download the .EVWP 010 Editor template here](https://github.com/zStatykz/MHW_EVWP_Template)
- [Download the Blender 2.79 plugin of this here](https://github.com/AsteriskAmpersand/Evwp-MHW-Importer)

# Bitflags

|  | Bitflag Value | Purpose |
| ------- | ------------- | ------- |
| Bitflags[0] | 00 | Moves the pendant from secondary models (LS sheath, Bow quiver) to main weapon models|
| Bitflags[1] | 00 | Unknown |
| Bitflags[2] | 00 | Unknown |
| Bitflags[3] | 00 | Seemingly has a delay effect for visible conditions, more testing needed |
| Bitflags[4] | 00 | Unknown, used by Safi'jiiva LS |