## Import Settings
**Clear scene before import**
Removes all objects and scene properties from the scene. While it's recommended to use the blender's New command, this will also work. Specially useful if calling the importer from a script.

**Only import high LOD parts**
Filters the mesh list to only those with LOD equal to 1 or 65535. For meshes exported with CrazyT's plugin it's recommended to leave this setting on as the file exported has abnormalities in meshparts that are not explicitly exported. 

<details><summary>A more complete technical explanation</summary>
<p>CrazyT's plugin is a port of Predator's MTFramework Model Plugin for 3dsmax. The plugin export function was the initial push into the mod3 format's research, and as such developed before much of the format's subtleties were understood. As a result the export function works by surgically editing the imported mod3. It will perform the least amounts of necessary operations possible by only modifying meshes modified. 

This however leads to complications because of the structure of the mesh headers, in particular VertexBase, VertexSub interaction and Faces' indexing. The mod3 still holds unedited or "deleted" meshes, if "Import only highest LOD" is used this meshes are still present just not visible in normal game usage. However this meshes are not updated on the export process. As a result VertexSub and VertexBase have incorrect values in the Meshpart Headers. This in turn means that when reading the mod3 errors may occur and the importer report it as corrupted, alternatively it might crash blender if it's correctly read but blender attempts to import this meshes.

This can be avoided by leaving "Import only Highest LOD parts" checked, as the importer will not attempt to import this problematic meshparts to blender. Exporting after importing will fix this as Asterisk's importer doesn't edit the original mod3 but creates a clean one.
</p>
</details>

