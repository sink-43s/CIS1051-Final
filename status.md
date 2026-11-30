# Status Report

#### Your name

Kavish Singh

#### Your section leader's name

Ristia Khondaker

#### Project title

ULTRON//OS: Woods Vacation Edition

***

Short answers for the below questions suffice. If you want to alter your plan for your project (and obtain approval for the same), be sure to email your section leader directly!

#### What have you done for your project so far?

So far, I have built a core 2D sidescrolling platformer engine in pygame with a custom split body sprite animated with separate torso and leg sprites, gravity and jump physics, screen flipping, and CSV maps from Tiled for platform collisions. I also built a separate Ultron_OS module that the protagonist eventually finds and will turn on from within the game which, so far, renders ASCII video and extracts and syncs audio tracks with a complete (but not yet integrated/coded) dialogue and strike reference guide to reference for the final chatbot.

#### What have you not done for your project yet?

I still need 1-2 cave screens, a terminal interaction trigger for the final cave screen (where the protagonist finds ultron), an on-screen thought box for the protagonist to state certain things that may/may not lead the player through the game, and wire the text input and dialogue for the Ultron bot while separating into a couple distinct endings.

#### What problems, if any, have you encountered?

I needed to align the separate torso and leg sprites and through the animation (they are still roughly half a pixel out of alignment) during moving and jumping sequences which took me a lot of time and still isn't as perfect as I would like, as well as issues with getting Tiled to export my 2D maps into CSV files which ended up breaking pygame and I could not find a stable fix basically anywhere. Syncing Ultron's audio playback with the ASCII video rendering is also surprisingly heavily taxing on the system, and in the first few iterations it would basically not run on any lower-end laptops and the framerate was not stable or fluid. I have gotten it to be mostly stable and work well, but it is still a heavily taxing playback system because it downscales a video (720-1080p, mostly 720p after I learned my lesson) to roughly 120x68 and map each pixel to an ASCII character. It is capped at 30fps to prevent large lags or freezing. 
