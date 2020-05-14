This is an attempt at producing an exhaustive list of useful Mrl3 Materials and how to control their properties. This is not a formal repository or compendium of them but a "useful Mrl3 and Materials to know about".

 # General Property Controls
 ## Transparency (controlled by Albedo's alpha but enabled in the MRL3)  
(thanks to Aragaki)  
 * Unknown 2 and 5 control the transparency values. 
 * Unknown 2 closer to 0 for more tolerance for transparency (higher values will have alpha 0 be more solid until alpha becomes nonexistant).
 * Unknown 5 on values 4 to 7 control for it to be gradual and not binary transparency.
<details>
  <summary>Reference Image on the Editor</summary>  

![](https://cdn.discordapp.com/attachments/526651450919485441/584407936491716608/Desktop_Screenshot_2019.06.01_-_22.43.19.34.png)  

0 = 100% transparent  

![](https://cdn.discordapp.com/attachments/526651450919485441/584408474046300186/prev.jpg)  

</details>

 ## Ditherless Transparency
 (thanks to NackDN)
 * Tested in material b3f9350a:44f2f535 (the general weapon material)
 * Set unknown 2 to "0," unknown 3 to "112," and unknown 4 to "1," as well as the Surface Direction to 1101 to achieve ditherless transparency
<details>
  <summary>Reference Images</summary>  

![](https://i.imgur.com/Tdi83Q6.png)  

Transparency With Dithering

![](https://i.imgur.com/wIoT9EL.png)

Transparency Without Dithering 

![](https://i.imgur.com/YV4Nvi9.png)

</details>

 ## Wave Emission
(Thanks to Statyk, Silvris and NackDN)
In the XM:
 * bUseWaveEmit - Swaps the emissive breathing to waving, still uses other emit options.
 * fAnimEmitWave - Number of waves per UV space. Higher numbers mean more waviness
 * fAnimEmitMin - Lowest brightness in the darker pert of the blue channels, similar to the breathing
 * fAnimEmitSpeed - Speed of waves going across

In the MRL3:
 * fRefractBlend__uiUNorm - Setting for enabling/disabling the panorama. Not too sure about fRefraction but they're right on top of "fPanoramaTile" so I think it might be mislabeled. 

 * Tested on standard weapon materials.



 # SCR_water_fall_Mt
_The Waterfall Trick_  
(First discovered by Jodo, used by Fabaji, documentation thanks to Asterisk)  
974599c3:e1b22780
 
 ## Resource Bindings
 * tFlowMap: Controls application of "waves".
 * tAlbedoMap: The Diffuse.
 * tNormalMap: NormalMap (the big "waves" gloss).
 * tEmissiveMap: Applies a tint, water has a natural glow/reflection.
 * tRMTMap: The RMT map (Metallic, Glossy, etc) [Untested].
 * tDetailNormalMap: The normal of the finer details (sand/rock like looking things).
 * tCubeMap: Lookup CubeMap in wikipedia.
 * tAlphaMap: Partially controls alpha but also relates to the secondary parameters.
 * SS: Do Not Touch This, This are samplers they aren't actually taking a texture.

 ## Properties
 ### Flow Controls:   
(tFlowMap)  
 * FlowStr: How much the Flow Map deforms the base texture  
 * FlowSpeed: How fast this deformation animates (Deformation animates from white to black)  
The deformation is the aplication of light and shadow simulating "waves". This are taken from the SS texture maps. Both green and red channels each correspond to a wave generator. Black is strong source and white is almost no movement/waves.

 ### Colour Transforms:  
 * UVTransformA: How much the colour of the Albedo of the texture mapped to UV1 is visible as applied to the texture.  
 * UVTransformA: How much the colour of the SS? of the texture mapped to UV2 is visible as applied to the texture.  
Raise the values so your albedo is more or less visible (on its specific channels) otherwise it will be washed out with the colour of water.

EmissiveMap only tints, water naturally glows.  
Base Factor filters the colours, but the UVTransform determines how they blend with the base material (overpower or act underneath).

Note that even if the colours aren't visible they ARE visible when the light shines through (noticeable with rainbow tinting for example).

 ### Scrolling:   
 * UVOffsetSpeedFactor. First value is horizontal scroll of the uv map for the albedo, goes from left to right. Second value is vertical scroll, from bottom to top.  
 * UVOffsetSpeedFactorDetail. No clue what this does. Tested somewhat extensively mixing it with other parameters but might have been lost because most of the mrl3 was deactivated for testing.  

 ## Easiest way of getting it running:
Pull from the Master List SCR_distortion_Mt

 # VFX_DistDisp_Mt
_The Glass Material_  
(First discovered by asdasdasd, brought to attention as a glass candidate by Silvris. Experimented on by Asterisk and Documentation made by Akko with editing by Asterisk.)  
vfx/mod/cm/md_etc/md_cm_awa000/md_cm_awa000.mrl3  
b5a8acc8:b79217f8  

 ## Resource Bindings
 * tDisplacementMap
 * tAlbedoMap: The Diffuse (Must be enabled on the default version)
 * tNormalMap: The Normal Map, requires a visible diffuse to show up
 * tCubeMap: A Cube Map (Lookup wikipedia)
 * tFlowMap

 ## Properties

 * Base Map Factor:  Intensity of Diffuse. Cannot be 0 for normal maps to display properly.
 * fCubeMapFactor_uiColor:  
Changes Color depending on the values set. The opacity of the color is active if "fMetalic_uiUNorm" is set to 2. 
The Amount set on each of the color slots seems to only change in a range of 0-50  
Slot 1:Cyan  
Slot 2:Magenta   
Slot 3:Yellow  
<details>  
  <summary>Reference Image</summary>  
  
  ![](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/VFX_Distort/002-CubeMapFactor.png?raw=true)  
  
</details>

 * fMetalic_uiNorm: Can enable or disable the "fCubeMapFactor_uiColor" setting the number from 1 to 2.
If all Slots of Color are set into a positive number, creating "Black", Metallic now turns into a Darkness Intensity Value through the glass.  
Can be set from 1 to higher than 1000.  
  
If all slots of color are set into a negative Number, Creating a "White" fog-like glass, Metallic now turns into White intensity through the glass. Setting from -1 to -100.  
<details>  
  <summary>Reference Image</summary>  
  
  ![](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/VFX_Distort/003-MetallicUNorm.png?raw=true)  
  
</details>
<details>  
  <summary>Reference Image</summary>  
  
  ![](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/VFX_Distort/004-MetalicUNormNeg.png?raw=true)  
  
</details>

 * Distortion Factor: Intensity of glass effect distortion and tesselation density.
<details>  
  <summary>Reference Image</summary>  
  
  ![](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/VFX_Distort/001-DistortionFactor.png?raw=true)  
  
</details>

 * fSpecular_uiUNorm: Changes the specular and indirectly the opacity of the Glass, Value seems to change the most from 0.0 to 2, Can be noticed most if fMetalic_uiNorm is active as White/Negative Values.
<details>  
  <summary>Reference Image</summary>  
  
  ![](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/VFX_Distort/005-SpecularUnorm.png)  
  
</details>

 * fRoughness_uiUNorm: Stronger than fSpecular_uiUNorm, works when values of Metalic and Color are active. Acts as a roughness value.
<details>  
  <summary>Reference Image</summary>  
  
  ![](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/VFX_Distort/006-RoughnessUNorm.png?raw=true)  
  
</details>

 * fUVTransformA: If there is no Diffuse Map Assigned the normal Map will not display.
Multiplies the amount of times the object reflects The Normal Map on surface. The Cube would display a lot of cubes inside it according to the numbers you set.  
1 and Second Value - Unknown  
3rd Value - Vertical Multiply Display  
4th Value - Horizontal Multiply display  
Changing the values to less than 1 (example 0.1) Will generate a distortion where the Box will be forced to display only 10% of the Normal Map on it.  
Recommended to change the "Distortion Factor" into higher values when using detailed normals.  

 * FUV TransformB: Unknown

 * fDisplacementFactor: Generates a distortion on the uv application, if over 200 it could make the NM look like water Texture. Works better if changing fFlowstrenght to atleast "2"
<details>  
  <summary>Reference Image</summary>  
  
  ![](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/VFX_Distort/007-FlowSpeed.png?raw=true)  
  
</details>

 * fFlowStrenght: Distorts the NM apparently on a Spherical projection, multiplying it and overlapping it on itself. Creating "wave like" textures when testing it with a Bricks normal Map.

 * fNormalFactor_uiNorm: Unknown

 * fOpacityFactor: If turned on higher value, the Glass can become a solid mirror with no transparency on the angles on which light bounces.
<details>  
  <summary>Reference Image</summary>  
  
  ![](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/VFX_Distort/008-OpacityFactor.png?raw=true)  
  
</details>

 * fVolumeBlend_uiSNorm: Counters fOpacityFactor, if Turned into same value there is no change on the Glass opacity.
<details>  
  <summary>Reference Image</summary>  
  
  ![](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/VFX_Distort/009-VolumeBlend.png?raw=true)  
  
</details>

 * fDistortionAngle: When set higher it can make the NM display almost invisible when stared at directly, it changes the Angled projection through the glass on camera positioning.
<details>  
  <summary>Reference Image</summary>  
  
  ![](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/VFX_Distort/010-DistortionAngle.png?raw=true)  
  
</details>

 * fDistortion: Being "1" a normal glass effect, it Changes the Normal map distortion dithering. Reduced into displaying even 1 or two colors reflected if set on higher value like "100".
<details>  
  <summary>Reference Image</summary>  
  
  ![](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/VFX_Distort/011-Distortion.png?raw=true)  
  
</details>

 * fSpecularFactor: Acts as a multiplier for the specular level set above.
<details>  
  <summary>Reference Image</summary>  
  
  ![](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/VFX_Distort/012-SpecularFactor.png?raw=true)  
  
</details>

 * fDiffuseChroma_uiNorm: Unkonwn

 * fSpecularChroma_uiNorm: When set higher it can make the Glass reflect Rainbow colors. Colors are Apparently not controlled by any map.
<details>  
  <summary>Reference Image</summary>  
  
  ![](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/VFX_Distort/013-SpecularChroma.png?raw=true)  
  
</details>

 * bRefractionEnable: When set to 0 but bVolumeBlendEnable to 1 the Cube reflections are gone, and its transparency is set to 0, but the SpecularChroma stays as a colorful shell with transparency.

 * bVolumeBlendEnable: When set to 0 but bRefractionEnable to 1 the Cube turns into a solid mirror with no transarency, but the Specular Chroma stays as a colorful shell covering it.  
Note: If both bRefractionEnable and bVolumeBlendEnable are turned to 0, the mesh will become a shiny mass full of Rainbow reflection, just like the UFO from the Palico armor.  
<details>  
  <summary>Reference Image</summary>  
  
  ![](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/VFX_Distort/014-SpecularChromaRefractions.png?raw=true)  
  
</details>
<details>  
  <summary>Reference Image</summary>  
  
  ![](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/VFX_Distort/015-VolumeBlendEnable.png?raw=true)  
  
</details>

 * fEmissiveBlendColor_uiColor:  Acting as 3 Slots of R-G-B, it chooses whats the Emission color generated by "fEmissiveBlendColorBlend_uiNorm", this only displays on the Shine reflected by the glass. Can also affect the color reflected Opacity.

 * fEmissiveBlendColorBlend_uiNorm: This defines the strenght amount of Emissive Color on the Glass reflection. Can also affect the color reflected Opacity.
<details>  
  <summary>Reference Image</summary>  
  
  ![](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/VFX_Distort/016-EmissiveColorBlend.png?raw=true)  
  
</details>

 * fEmissiveBlendRimParam: Coats the glass in a refleted color, also changes it's brightness as Emission.

1st Slot: Affects how the whole color will coat the object, can be used for Dying Glass into a selected color modifying the fEmissiveBlendColor values.  
2nd Slot: Shows the same effects as slot 1.  
3rd Slot: Affects how bright the color fEmissiveBlendColor is.  

 * finnerOffsetScale: Adds a distortion to the texture, and also camera clipping depending on the camera position, higher value is more distortion and closer clipping.
<details>  
  <summary>Reference Image</summary>  
  
  ![](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/VFX_Distort/017-InnerOffsetScale.png?raw=true)  
  
</details>

 * fVelocityAttn: Unknown

 * fNormalDecalBlend_uiUNorm: unknown

 # Ch_Skin_Mt
(Thanks to Karbon)  
5b4b74e7:71bd05ca

 ## Resource Bindings
 * tSkinMap: Texture from where it picks skin colours.

 ## Properties:
Reads player skin colour from a palette in tSkinMap and applies it over the diffuse.

 # Ch_EC021_Mt__2
_The Jellyfish Material_  
(Discovered by Jodo, documentation by Jodo and Asterisk)  
6c101d94:b9970a36  
Animated lights. The normal map controls animated lights. Blue channel is the temporal axis (from blue to black over time), alpha channel for what zones are affected by the sequential lights. The EM produces permanent light.


  # Ch_EM105_Mt__wing  
_Xeno'Jiiva Material_  
(Documented by Asterisk)  
2d1715b:e5e0036d  
Displacement map allows simulating pulsating materials. The Displacement map controls it. The alpha allows masking sections. For each channel 75% means no deformation, 0% in a channel means -100% of the distance will be oscillated over, 100% of a channel means +100% of the distance will be oscillated over. Red is the x-axis, Green is the y-axis, Blue is the z-axis. The origin over which the transform is done is set as a point of origin in the constant buffer called fVpivot, which is a 3d vector.

 # Landscape_Flow_Mt__4  
_The Magma Cape_  
(Discovery and documentation by asdasdasdasdasd)  
Flowing magma material.  
 ## Easiest way of getting it running:  
Pull from \stage\st105\st105_K\mod\st105_K.mrl3
Shader Hash: 36701f3d:b15e316b

 # VFX_Tornado_Mt__3
 _Tornado_  
 (Discovery and documentation by asdasdasdasdasd)  
 Animated texture of whisp like material.
 <details>
  <summary>Tornado Base</summary>  

  ![](https://cdn.discordapp.com/attachments/482209747165118464/590460508445081622/unknown.png)  

 </details>
 <details>
  <summary>Tornado -1f00 Surface Direction</summary>  

  ![](https://cdn.discordapp.com/attachments/482209747165118464/590460987367227404/unknown.png)  

 </details>
 <details>
  <summary>Tornado Emissiveness Edited (femissivepow)</summary>  
  
  ![](https://cdn.discordapp.com/attachments/482209747165118464/590461649509679107/unknown.png)  
  
 </details> 
 
 
 ## Easiest way of getting it running:  
 vfx\mod\em\em121\md_em121_001\md_em121_001  
 Shader Hash: 820d83a0:b132fee6  

 # asdasdasdasdasd Abridged List of Materials
 
 ## Landscape_Flow_Mt__1
  _Slow Lava_  
 Slower lava, you can see the rocks below more
 stage\st105\st105_O\mod\st105_O
 Shader Id: 35e47898:d4301924
 
 ## SCR_waterNoLit_Land_Under_Mt__134  
 Some kind of translucent thing  
 stage\st105\st105_O\mod\st105_O_waterunder
  <details>  
 <summary>
 Sample
 </summary>  

![](https://cdn.discordapp.com/attachments/482209747165118464/588271962611122206/1.png)  

 </details>
 
 ## SCR_waterNoLit_Land_Under_Mt__138
 Odd Transluscency Properties  
 <details>
 <summary>
 Original surface direction: 110c
 </summary>  

 ![](https://cdn.discordapp.com/attachments/482209747165118464/588271992143347712/3.png)  

 </details>
 <details>
 <summary>
 After changing it to -1f00
 </summary>  

   ![](https://cdn.discordapp.com/attachments/482209747165118464/588272016495476736/22.png)  

 </details>


 ## SCR_water_fall_Mt__144
 A variation of the waterfall material.  
 stage\st105\st105_O\mod\st105_O_waterunder

 <details>  
 <summary>
 Sample
 </summary>  

![](https://cdn.discordapp.com/attachments/482209747165118464/588272521418375168/unknown.png)  

 </details>
 
  ## SCR_water_Land_Mt__138
 Strongly distorting waterfall.  
 stage\st105\st105_O\mod\st105_O_water1
 <details>  
 <summary>
 Sample
 </summary>  

![](https://cdn.discordapp.com/attachments/482209747165118464/588272985916571658/unknown.png)  

 </details>
 
  ## VFX_EmissiveFog_Mt__3
 Strongly distorting fog.  
 vfx\mod\stage\box\box120\box120_042_00\md_ef_box120_042_00_00
 <details>  
 <summary>
 Sample
 </summary>  

![](https://cdn.discordapp.com/attachments/482209747165118464/588280894348066816/unknown.png)  

 </details>
 
 ## VFX_EmissiveFog_Mt__3
 Strongly distorting fog.  
 vfx\mod\stage\md_stage_an\md_stage_an001
 <details>  
 <summary>
 Sample
 </summary>  

![](https://cdn.discordapp.com/attachments/482209747165118464/588282012943646722/unknown.png)  

 </details>
 
 
 ## VFX_Flood_Mt__2
 Strongly distorting animated liquid. Epileptic cape, changes between black and skin color.  
 vfx\mod\stage\st101\st101_L\md_st101_L_00
 <details>  
 <summary>
 Sample
 </summary>  

![](https://cdn.discordapp.com/attachments/482209747165118464/588282874772455426/unknown.png)  

 </details>
 
  ## VFX_Water_Mt__2
 A more transparent water cape.  
 vfx\mod\gm\gm000\gm000_113\md_gm000_113_00
 <details>  
 <summary>
 Sample
 </summary>  

![](https://cdn.discordapp.com/attachments/482209747165118464/588284818010144809/unknown.png)  

 </details>
 
  ## VFX_SandFall_Mt__2
 Animated sand falling, distortion like fur.  
 vfx\mod\em\em007\md_em007_000\md_em007_000
 <details>  
 <summary>
 Sample
 </summary>  

![](https://cdn.discordapp.com/attachments/482209747165118464/588289567338135552/unknown.png)  

 </details>
 
  ## SCR_Flow_Dir_Mt__2
 Animated mud.  
 vfx\mod\em\em044\md_em044_000\md_em044_000
 <details>  
 <summary>
 Sample
 </summary>  

![](https://cdn.discordapp.com/attachments/482209747165118464/588290105299566593/unknown.png)  

 </details>
 
  ## VFX_DispWave_Mt__2
 Displacement wave.  
 vfx\mod\em\em102\md_em102_001\md_cm_wave001
 <details>  
 <summary>
 Sample
 </summary>  

![](https://cdn.discordapp.com/attachments/482209747165118464/588290900560445440/unknown.png)  

 </details>
 
   ## VFX_DistDisp_Mt__3
 Displacement wave with colour cycling. Also useful to get glass like effects since it's glass-like see through (thanks to Silvris for this observation).
 vfx\mod\cm\md_etc\md_cm_awa000\md_cm_awa000
 <details>  
 <summary>
 Sample
 </summary>  

![](https://cdn.discordapp.com/attachments/482209747165118464/588291724900564992/unknown.png)  

 </details>
 
   ## VFX_DistDispW_Mt__2
 Recolours things when seen through it.  
 vfx\mod\cm\md_liquid\md_cm_mud000\md_cm_mud001
 <details>  
 <summary>
 Sample
 </summary>  

![](https://cdn.discordapp.com/attachments/482209747165118464/588292858621198337/unknown.png)  

 </details>
 
   ## SCR_FlagWave_Mt__1
 Animated foam effect.  
 Assets\stage\stm750\stm750_000_00\stm750_000_00
 <details>  
 <summary>
 Sample
 </summary>  

![](https://cdn.discordapp.com/attachments/482209747165118464/588295932697772042/unknown.png)  

 </details>

# A quick list of materials:
* st104_A_01 geyser smoke animation
* st104_air_00 some kind of air that gous upwards
* st104_B_00 ???
* st104_B_01 waterfall
* st104_C_00 some kind of ashes falling from the sky
* st104_drop_00 ???
* st104_drop_01 ???
* st104_E_01 ???
* st104_F_00 ???
* st104_G_00 small white gas clouds
* st104_G_01 waterfall with rocks falling + waves
* st104_G_02 yellow gas cloud ?
* st104_G_03 waterfall plus hard waves big efx
* st104_H_00 yellow geyser gas?
* st104_H_01 water drops falling from the sky
* st104_I_00 white gas clouds big effects?
* st104_J_00 white gas clouds big effects?
* st104_K_00 little gas clouds with some kind of dust in the sky
* st104_K_01 2 waterfalls plus some rain drops?
* st104_K_02 little effluvial smoke coming from the floor at random spots
* st104_K_03 some bright lights coming up from the floor
* st104_L_00 some kind of dust in the sky
* st104_L_01 2 waterfalls and some water drops falling from the sky
* st104_L_02 some kind of effluvial smoke coming from the floor
* st104_L_03 some kind of white dust coming from the floor
* st104_M_00 some kind of water splash?
* st104_M_01 another waterfall with rain drops falling from the sky
* st104_M_02 white dust floating in the sky
* st104_N_01 ???
* st104_O_00 some kind of white dust floating in the sky
* st104_P_00 waves clashing
* st104_P_01 big red watrerfall very FPS consuming
* st104_Q_00 white dust coming from the floor then transform into white clouds
* st104_Q_01 3 waterfalls
* st104_rain_00 rain?
* st104_rain_01
* st104_rain_02
* st104_T_01 2 waterfalls
* st104_taki_01 some kind of effluvial cloud or water splash?
* st104_Z_01 strings of mud/water? falling from the sky
* st104_U_00 little gas cloud
* /em_st
* st104_dra_00 white dust floating around
* st104_dra_H_00 bigger white dust floating around
* st104_dra_I_00 little white dust floating around
* st104_dra_K_00 white dust floating around
* st104_dra_L_00 bigger white dust floating around
* st104_dra_M_00 little white dust floating around
