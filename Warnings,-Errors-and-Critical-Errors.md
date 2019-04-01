Asterisk's Importer-Exporter plugin comes with extended error handling and reporting capabilities. Most notably errors don't immediately halt execution of the process but are instead logged and only raised until the end of section.

To access the warnings and errors log open the Windows' Console through Window > Toggle_System_Console.  

![](https://cdn.discordapp.com/attachments/521438182311460879/562083934192795662/unknown.png)

The plugin makes a difference between 3 types of errors. Catastrophic Errors, Recoverable Errors and Plugin Errors.

## Catastrophic Errors

Catastrophic errors are errors which the plugin will not recover from that are found in the model. Catastrophic errors by their very definition cannot be turned off.

### Blocktype Impossible

Indicates that the mesh properties cannot be satisfied by any MTFramework Blocktype as such it requires removing elements so it fits within one of them. Fixed by editing the mesh to remove the properties listed on the error so that they fall within the ranges of the MTFramework Blocktypes.

### Vertex/Face Count Overflow

Indicates a mesh has over 65535 vertices/faces (the limit of a short which the VertexCount and FaceCount variable are). Fixed by splitting a mesh into multiple parts or simplifying the mesh.

### UV Layers Missing:

Indicates a mesh is completely lacking a UV Map. Fixed by UV Mapping the mesh, either manually or through unwrapping.

### Skeleton Root Error:

Indicates there is no skeleton hint empty. This does not mean that models without a skeleton are not possible. However because of the exporter design there has to be at least one empty to represent an empty skeleton tree. Skeletons are read from the children of an unparented empty. There can only be one empty unparented Empty object on the scene as a result. Fixed by adding a parentless empty if 0 candidates are found, and grouping all unparented empties under a single dummy one if multiple are found.

## Recoverable Errors:
