So some people want a clean save for whatever good reason, in save slot 2, that isn't touched by progress in save 1. This is a brief overview on how to do that with hex. 

**1.** Save unencrypted in the save editor (not over your original save)

**2.** Using a hex editor the blocks are:

Save1000 (slot 1): 0x003004DC - 0x003F65EB
Save2000 (slot 2): 0x003F65EC - 0x004EC6FB
Save3000 (slot 3): 0x004EC6FC - End of file

So if you copy the data from one