This is an attempt at producing an exhaustive list of useful Mrl3 Materials and how to control their properties. This is not a formal repository or compendium of them but a "useful Mrl3 and Materials to know about".

 # SCR_water_fall_Mt
(thanks to Asterisk)  
974599c3:e1b22780
 
 ## Resource Bindings
 * tFlowMap: Controls application of "waves".
 * tAlbedoMap: The Diffuse.
 * tNormalMap: NormalMap (the big "waves" gloss).
 * tEmissiveMap: Applies a tint, water has a natural glow/reflection.
 * tRMTMap: The RMT map (Metallic, Glossy, etc) [Untested].
 * tDetailNormalMap: The normal of the finer details (sand/rock like looking things).
 * tCubeMap: Lookup CubeMap in wikipedia.
 * tAlphaMap: No clue (Testing fails to show what it does, might be tied to parameters in non intuitive ways, requires more testing).
 * SS: Do Not Touch This, This are samplers they aren't actually taking a texture.

 ## Properties
 ### Flow Controls:   
(tFlowMap)
FlowStr: How much the Flow Map deforms the base texture
FlowSpeed: How fast this deformation animates (Deformation animates from white to black)
The deformation is the aplication of light and shadow simulating "waves". This are taken from the SS texture maps. Both green and red channels each correspond to a wave generator. Black is strong source and white is almost no movement/waves.

 ### Colour Transforms:  
UVTransformA: How much the colour of the Albedo of the texture mapped to UV1 is visible as applied to the texture.
UVTransformA: How much the colour of the SS? of the texture mapped to UV2 is visible as applied to the texture.
Raise the values so your albedo is more or less visible (on its specific channels) otherwise it will be washed out with the colour of water.

EmissiveMap only tints, water naturally glows.  
Base Factor filters the colours, but the UVTransform determines how they blend with the base material (overpower or act underneath).

Note that even if the colours aren't visible they ARE visible when the light shines through (noticeable with rainbow tinting for example).

 ### Scrolling:  
UVOffsetSpeedFactor. First value is horizontal scroll of the uv map for the albedo, goes from left to right. Second value is vertical scroll, from bottom to top.
UVOffsetSpeedFactorDetail. No clue what this does. Tested somewhat extensively mixing it with other parameters but might have been lost because most of the mrl3 was deactivated for testing.

 ## Easiest way of getting it running:
Nuke all materials except this one from Master List and drag your other materials into this. The order of textures apparently matters for this type of render.

 # Ch_Skin_Mt
(Thanks to Karbon)  
5b4b74e7:71bd05ca

 ## Resource Bindings
 * tSkinMap: Texture from where it picks skin colours.

 ## Properties:
Reads player skin colour from a palette in tSkinMap and applies it over the diffuse.