FM stands for Fur Map. This is an example of a Fur Map from MHW:

[![Image 1](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/FM-Textures-(Fur-Maps)/image_1.png?raw=true)]

The blue channel determines intensity of the fur effect, red and green determine the directions and application of light on the section. [Under extreme material parameters (mrl3) it becomes glass.](https://github.com/Ezekial711/MonsterHunterWorldModding/wiki/How-To-Achieve-Glass-Texture)

It's important to note that the fur effect is not exactly equivalent to length, it's the intensity of the transformations the game applies to the diffuse when fur is applied. In most cases it can be conflated with length however.

Blue determines the presence of fur. Red determines the direction ([0°,180°] mapped to [0,255]). Green similarly to red affects direction but of another layer of the fur. The Green layer of fur is more prominent than the red but both are visible under most circumstances.

The way the game renders the FM is roughly thus:
[![Image 2](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/FM-Textures-(Fur-Maps)/image_2.png?raw=true)]

The inverse process is how one paints their own furmaps. For simplicity sake only a red-blue fur map is shown but the process is analogous on the green channel.
[![Image 3](https://github.com/Ezekial711/MonsterHunterWorldModding/blob/master/FM-Textures-(Fur-Maps)/image_3.png?raw=true)]

Credit to Asterisk for the documentation, and Miralis for the confirmation testing.