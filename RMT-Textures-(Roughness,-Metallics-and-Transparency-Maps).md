RMT files stand for Roughness, Metallicness and Transparency (Subsurface Scattering or SSS) mapping.

Each channel corresponds to one of the properties.

Red correpsonds to SSS. The lower the value the more SSS will apply to the painted area. The curve is not uniform on most of the samples I have checked. it's very aggressive around the 200 mark. 180 and 220 are EXTREMELY different comapred to 140 to 180 for example and the converse also holds at 220 and 255 being extremely similar.

Green corresponds to metallicness, this aplies a dark highly reflective tint to the area. The higher the value the more it's darkened and the more it will reflect.

Blue corresponds to roughness. I haven't found any file making major use of it.

On top of the mapping the way the mappings are applied (SSS radius and green darkness tinting) are also controlled by the mrl3. Different mrl3 have this values in different locations within the material's float array.

An important note to keep in mind is that because SSS is maxed at 0 making a black RMT is not the same as no RMT. A pure red RMT is equivalent to null RMT.