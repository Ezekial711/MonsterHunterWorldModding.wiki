Before starting this tutorial you need to have [ReShade]( https://reshade.me/) already installed in your copy of Monster Hunter World. The tutorial will not deal with this part of the process. 

## Installing the necessary files

 * First download Asterisk's Green Screen Setup (https://www.nexusmods.com/monsterhunterworld/mods/635). Select the version that suit your needs.
 * Download Valeour Green Screen ReShade Preset (https://github.com/Valeour/green-screen-depth).

* Debug Map: It's a wide empty expanse, useful if you only want your character and or cat to be visible without having to deal with props and ground getting in the way.
* Invisible Weapon: What it says in the tin.
* Invisible Body: When you want to remove your hunter from sight. Warning because of how necks are handled it makes all male heads be invisible (AC:Unity mode).

### Mod Installation
Installing mods is a simple process. Simply drag the nativePC folder to the same folder the game's exe is in.

![](https://cdn.discordapp.com/attachments/521438182311460879/524799280481959947/unknown.png)

Installing the ReShade preset is also a smooth process. Simply drag the fx files to your shaders folder.

![](https://media.discordapp.net/attachments/521438182311460879/524799292070690846/unknown.png)

### Setup Helpers
The invisible armour is the Leather Armour Alpha.

![](https://media.discordapp.net/attachments/521438182311460879/524799316255178762/unknown.png)

The invisible weapon is the Hunter's Knife I (Sword and Shield).

![](https://media.discordapp.net/attachments/521438182311460879/524799347972374548/unknown.png)

The quest for the debug map is the 2 star optional "The Great Glutton".

![](https://media.discordapp.net/attachments/521438182311460879/524799373549371412/unknown.png)
![](https://media.discordapp.net/attachments/521438182311460879/524799390871977986/unknown.png)
![](https://media.discordapp.net/attachments/521438182311460879/524799407556788225/unknown.png)
![](https://media.discordapp.net/attachments/521438182311460879/524799426146074624/unknown.png)

### Activating the Shader

First make sure to disable HUD since otherwise depth calculations might fail.

![](https://cdn.discordapp.com/attachments/521438182311460879/524799442566512640/unknown.png)

Open Reshade options and on your settings look for GreenScreenDepth. Toggle it and then look for it's settings on the bottom pane. If you can't find the bottom pane ensure you are in configuration mode in settings.

Use this value to fine tune the distance behind which the green screen will be set. If the green doesn't appear in settings switch to performance and then back to configuration.

![](https://cdn.discordapp.com/attachments/521438182311460879/524799464766963762/unknown.png)
![](https://cdn.discordapp.com/attachments/521438182311460879/524799487735103508/unknown.png)