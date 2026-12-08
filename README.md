# Ultron//OS
**Course:** CIS 1051 Final Project

A short 2D platformer built in Python with Pygame, ending in a text-based terminal encounter with Ultron. The premise is some guy gets dared to find Ultron in the forest, explores 3 screens of woods and 1 screen of ruins while having absurd pseudophilosophical thoughts, and then has to prove he actually saw Ultron.

## What's in the Game
- **4-Screen Platformer (`main.py`):** Run-and-jump movement across four Tiled maps with inner-monologue banners (`monologue.py`) popping up along the way.
- **Ultron's Terminal Puzzle (`UltronFinal/ultron_terminal.py`):** Type questions or bait into the console. Insults and random nonsense push up his **Rage Meter** (`10% -> 100%`), while asking real questions earns **Proof** so you can type `exit` and walk away alive.
- **Live ASCII Video Playback:** Renders short video clips into real-time colored ASCII art synced with audio using OpenCV and FFmpeg.

## Controls
- **Move:** `A` / `D` or `Left` / `Right` Arrow Keys
- **Jump:** `Space`, `W`, or `Up` Arrow Key
- **Terminal:** Type a prompt and press `Enter` (type `exit` once you have earned `2` proofs)
- **Restart (Ending Screen):** `R`

## How to Run It
1. Make sure **Python 3.10+** is installed.
2. Install the Python dependencies:
   ```bash
   pip install pygame opencv-python numpy imageio-ffmpeg
   ```
3. Run the game from the root folder:
   ```bash
   python main.py
   ```

## Challenges, Lessons Learned & Reflection
- **Colored ASCII Video Framerate & Sync:** Rendering real-time colored ASCII frames from `.mp4` clips with synced audio using OpenCV and FFmpeg initially caused heavy lag and oversized files. I solved this by largely compressing the video assets with FFmpeg (`imageio-ffmpeg`), shrinking each clip under 1 MB and dramatically improving in-game framerate and responsiveness.
- **Tiled Map & Asset Path Management:** Wiring up Tiled `.tsx` tilesets, CSV collision/visual layers, and nested sprite folders taught me how finnicky relative file paths can be across machines. Filtering down to only the actively referenced tiles made the project (hopefully) self-contained and portable.
- **What I Enjoyed:** Blending a classic Pygame platformer with an interactive terminal state machine—and seeing Ultron's reactions render live as colored ASCII video—was by far the most rewarding part of the build.

## Credits
- **Environment & Tileset Art:** *Stringstar Fields* by Trixie on itch.io
- **Character & More Enviro Art:** *Run Like Hell: Shadow Mines* by Waxx on itch.io
- **Ultron Clips & Likeness:** Marvel Studios (*Avengers: Age of Ultron*)

## Fair Use & License
This is a non-commercial student parody project made for a class assignment. Ultron and related characters belong to Marvel Entertainment / The Walt Disney Company. All video clips are under 30 seconds, heavily visually altered into colorful ASCII art, and used in a transformative satirical game context.

The original Python source code in this repository is licensed under the [MIT License](LICENSE). Third-party art assets and video clips remain the property of their respective creators as credited above.
