# Ultron//OS

A short 2D platformer built in Python with Pygame, ending in a text-based terminal encounter with Ultron. You explore 3 screens of forest and one screen of ruins while your character randomly monologues and is then stuck trying to get proof Ultron is real.

## What's in the Game
- **4-Screen Platformer:** Run-and-jump movement across four Tiled maps with inner-monologue banners popping up along the way.
- **Ultron's Terminal Puzzle:** Type questions or bait into the console. Insults and random nonsense push up his Rage Meter, while asking real questions earns Proof so you can type `exit` and walk away alive.
- **Live ASCII Video Playback:** Renders short video clips into real-time colored ASCII art synced with audio using OpenCV and FFmpeg.

## Controls
- **Move:** `A` / `D` or `Left` / `Right` Arrow Keys
- **Jump:** `Space`, `W`, or `Up` Arrow Key
- **Terminal:** Type a prompt and press `Enter` (type `exit` once you have earned `2` proofs)
- **Restart (Ending Screen):** `R`

## How to Run It
1. Make sure **Python 3.10+** and **FFmpeg** are installed and available in your system PATH.
2. Install the Python dependencies:
   ```bash
   pip install pygame opencv-python numpy
   ```
3. Run the game from the root folder:
   ```bash
   python main.py
   ```

## Credits
- **Environment & Tileset Art:** *Stringstar Fields* by Trixie on itch.io
- **Character & More Enviro Art:** *Run Like Hell: Shadow Mines* by Waxx on itch.io
- **Ultron Clips & Likeness:** Marvel Studios (*Avengers: Age of Ultron*)

## Fair Use & License
This is a non-commercial student parody project made for a class assignment. Ultron and related characters belong to Marvel Entertainment / The Walt Disney Company. All video clips are under 30 seconds, heavily visually altered into colorful ASCII art, and used in a transformative satirical game context.

The original Python source code in this repository is licensed under the [MIT License](LICENSE). Third-party art assets and video clips remain the property of their respective creators as credited above.
