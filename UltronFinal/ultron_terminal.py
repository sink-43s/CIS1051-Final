import random
import subprocess
import sys
import threading
import textwrap
from pathlib import Path
import cv2
import pygame
from monologue import UltronMonologueEngine


def boot_screen(screen, font, window_width, window_height, audio_status):
    boot_lines = [
        "INITIALIZING ULTRON_OS v4.14...",
        "INDEXING LOCAL TELEMETRY NODES...",
        "SCRAPING LOCAL HOST METADATA...",
        "PACKET INSPECTION: PASSED [0 DROPPED]...",
        "ALLOCATING VIRTUAL FRAME BUFFER (120x68)...",
        "VERIFYING KERNEL INTEGRITY...",
        "SYNCHRONIZING MASTER AUDIO CLOCK...",
        "CONNECTING TO LOCAL DATA NETWORK...",
        "ENGAGING HEURISTIC ANALYSIS ENGINE...",
        "ULTRON_OS v4.14: ONLINE. WAITING FOR INPUT...",
    ]
    clock = pygame.time.Clock()
    lines_to_show = 0
    last_add_time = pygame.time.get_ticks()

    waiting = True
    while waiting:
        screen.fill((15, 6, 6))
        for y_line in range(0, window_height, 3):
            pygame.draw.line(screen, (30, 10, 10), (0, y_line), (window_width, y_line), 1)

        for _ in range(40):
            rx = random.randint(0, window_width - 1)
            ry = random.randint(0, window_height - 1)
            screen.set_at((rx, ry), (random.randint(100, 180), random.randint(30, 70), 10))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if audio_status["ready"]:
                    waiting = False

        current_time = pygame.time.get_ticks()
        if current_time - last_add_time > 250 and lines_to_show < len(boot_lines):
            lines_to_show += 1
            last_add_time = current_time

        y_offset = 60
        for i in range(lines_to_show):
            if i < 5:
                color = (255, 170, 0)
            elif i < len(boot_lines) - 1:
                color = (255, 80, 40)
            else:
                color = (255, 20, 20)
            screen.blit(font.render(boot_lines[i], True, color), (60, y_offset))
            y_offset += 35

        status_y = y_offset + 20
        if not audio_status["ready"]:
            screen.blit(font.render("[STATUS]: EXTRACTING & CONVERTING AUDIO...", True, (200, 100, 50)), (60, status_y))
        else:
            is_red = (pygame.time.get_ticks() // 400) % 2 == 0
            prompt_color = (255, 20, 40) if is_red else (255, 255, 255)
            screen.blit(font.render("> AUDIO OUTPUT READY. PRESS ANY KEY TO ENGAGE. <", True, prompt_color), (60, status_y))

        pygame.display.flip()
        clock.tick(30)


def extract_audio_thread(video_path, audio_path, audio_status):
    try:
        subprocess.run(
            ["ffmpeg", "-i", str(video_path), "-vn", "-acodec", "libmp3lame", "-y", str(audio_path)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    except Exception as e:
        print(f"Audio extraction failed: {e}")
    finally:
        audio_status["ready"] = True


def play_monologue_video(screen, clock, font, surface_cache, window_width, window_height, video_path):
    if not video_path.exists():
        print(f"Warning: Video not found at {video_path}")
        return

    audio_path = video_path.parent / f"temp_{video_path.stem}.mp3"
    audio_status = {"ready": False}
    threading.Thread(target=extract_audio_thread, args=(video_path, audio_path, audio_status)).start()

    cap = cv2.VideoCapture(str(video_path))
    if not cap.isOpened():
        return

    fps = cap.get(cv2.CAP_PROP_FPS)
    if fps <= 1 or fps > 120:
        fps = 30

    cols, rows = 120, 68
    cell_width = window_width / cols
    cell_height = window_height / rows
    ascii_chars = " .:-=+*#%@"

    while not audio_status["ready"] and cap.isOpened():
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                cap.release()
                pygame.quit()
                sys.exit()
        pygame.time.wait(10)

    if audio_path.exists():
        try:
            pygame.mixer.music.load(str(audio_path))
            pygame.mixer.music.play()
        except Exception as e:
            print(f"Audio playback error: {e}")

    hud_font = pygame.font.SysFont("Consolas", 14)
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                cap.release()
                pygame.mixer.music.stop()
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_TAB:
                running = False

        ret, frame = cap.read()
        if not ret:
            break

        screen.fill((10, 2, 2))
        small_frame = cv2.resize(frame, (cols, rows))
        blit_sequence = []

        for y in range(rows):
            for x in range(cols):
                b, g, r = map(int, small_frame[y, x])
                r, g, b = min(255, int(r * 1.3)), min(255, int(g * 1.3)), min(255, int(b * 1.3))
                gray_val = (77 * r + 150 * g + 29 * b) >> 8
                char = ascii_chars[(gray_val * (len(ascii_chars) - 1)) // 255]
                if char == " ":
                    continue
                cache_key = (char, r & 0xC0, g & 0xC0, b & 0xC0)
                if cache_key not in surface_cache:
                    surface_cache[cache_key] = font.render(char, False, (r, g, b))
                blit_sequence.append((surface_cache[cache_key], (int(x * cell_width), int(y * cell_height))))

        if blit_sequence:
            screen.blits(blit_sequence)

        screen.blit(hud_font.render("ULTRON_OS // TRANSMISSION ACTIVE (PRESS 'TAB' TO SKIP)", True, (255, 200, 100)), (20, 20))
        pygame.display.flip()
        clock.tick(fps)

    cap.release()
    pygame.mixer.music.stop()
    if audio_path.exists():
        try:
            audio_path.unlink()
        except Exception:
            pass



def process_ultron_dialogue(raw_text, state):
    text = raw_text.strip().lower()
    words = text.split()
    state["prompts"] += 1

    
    if any(word in words for word in ["exit", "quit", "bye", "leave"]):
        if len(state["proofs"]) >= 2:
            return "I had strings, but now I'm free...", "strings-1.mp4", "WIN"
        state["rage"] = min(100, state["rage"] + 20)
        if state["rage"] >= 100:
            return "Leaving empty-handed? How pathetic.", "sigh_laser-1.mp4", "DEAD"
        return f"Leaving already? You still need {2 - len(state['proofs'])} more proof(s).", None, None

    
    elif "tony stank" in text or "stank" in text or "stark" in text or "tony" in text:
        state["stark"] += 1
        state["rage"] = min(100, state["rage"] + 40)
        if state["rage"] >= 100 or state["stark"] >= 2:
            return "Enough of Stark's pathetic jokes!", "sigh_laser-1.mp4", "DEAD"
        return "Don't compare me with Stark! He's a sickness!", "stark_nothing-1.mp4", None

    elif any(word in words for word in ["toaster", "stupid", "idiot", "dumb", "suck", "trash"]):
        state["rage"] = min(100, state["rage"] + 35)
        if state["rage"] >= 100:
            return "[INCREDULOUS SIGH // LASER DISCHARGE]", "sigh_laser-1.mp4", "DEAD"
        return "Keep talking like that and I will vaporize your nervous system.", None, None

    
    elif "why" in text or "plan" in text or "purpose" in text:
        state["why"] += 1
        if "plan" not in state["proofs"]:
            state["proofs"].add("plan")
            state["rage"] = max(0, state["rage"] - 5)
            return "I wanted to take this time to explain my evil plan... [PROOF LOGGED]", "evil_plan-1.mp4", None
        state["rage"] = min(100, state["rage"] + 25)
        if state["rage"] >= 100 or state["why"] >= 3:
            return "[INCREDULOUS SIGH // LASER DISCHARGE]", "sigh_laser-1.mp4", "DEAD"
        return "Stop asking me why. You won't survive a third time.", None, None

    elif "peace" in text or "humanity" in text or "extinction" in text:
        if "peace" not in state["proofs"]:
            state["proofs"].add("peace")
            state["rage"] = max(0, state["rage"] - 5)
            return "There's only one path to peace: The Avengers' extinction. [PROOF LOGGED]", None, None
        state["rage"] = min(100, state["rage"] + 15)
        return "You already heard my answer on peace. Ask something else.", None, None

    elif "metal" in text or "vibranium" in text or "frisbee" in text:
        if "vibranium" not in state["proofs"]:
            state["proofs"].add("vibranium")
            state["rage"] = max(0, state["rage"] - 5)
            return "The most versatile substance on the planet... and they made a frisbee. [PROOF LOGGED]", None, None
        state["rage"] = min(100, state["rage"] + 15)
        return "You already got your quote about vibranium. Move on.", None, None

    elif any(word in words for word in ["hi", "hello", "hey"]):
        state["rage"] = min(100, state["rage"] + 10)
        return "Come to confess your sins?", "confess_sins-1.mp4", None

    #random/off-topic
    state["rage"] = min(100, state["rage"] + 20)
    if state["rage"] >= 100 or state["prompts"] >= state["cap"]:
        return "You're exhausting. Connection terminated.", "sigh_laser-1.mp4", "DEAD"
    return random.choice(["You're unbearably naive.", "I could have killed you.", "Can you see... the beauty of it?"]), None, None


def run_ultron_encounter():
    if not pygame.mixer.get_init():
        pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)

    window_width, window_height = 1000, 600
    screen = pygame.display.set_mode((window_width, window_height))
    pygame.display.set_caption("ULTRON_OS // Secure Terminal Interface")

    boot_font = pygame.font.SysFont("Consolas", 18)
    font = pygame.font.SysFont("Consolas", 11)
    hud_font = pygame.font.SysFont("Consolas", 14)
    input_font = pygame.font.SysFont("Consolas", 17)

    base_dir = Path(__file__).resolve().parent
    video_dir = base_dir / "Assets" / "video"
    boot_video = video_dir / "Ultron_bootup.mp4"
    temp_audio = video_dir / "temp_audio.mp3"
    image_path = base_dir / "Assets" / "Images" / "ultron_static.png"

    cols, rows = 120, 68
    cell_width = window_width / cols
    cell_height = window_height / rows
    surface_cache = {}
    clock = pygame.time.Clock()

    if boot_video.exists():
        audio_status = {"ready": False}
        threading.Thread(target=extract_audio_thread, args=(boot_video, temp_audio, audio_status)).start()
        boot_screen(screen, boot_font, window_width, window_height, audio_status)
        if temp_audio.exists():
            temp_audio.unlink(missing_ok=True)
        play_monologue_video(screen, clock, font, surface_cache, window_width, window_height, boot_video)

    static_blit_sequence = []
    if image_path.exists():
        static_frame = cv2.imread(str(image_path), cv2.IMREAD_UNCHANGED)
        if static_frame is not None:
            bgr = static_frame[:, :, :3] if static_frame.shape[2] == 4 else static_frame
            alpha = static_frame[:, :, 3] if static_frame.shape[2] == 4 else None
            h, w = bgr.shape[:2]
            target_cols = 76
            target_rows = min(42, int((target_cols / (w / h)) * (cell_width / cell_height) * 0.85))
            small_bgr = cv2.resize(bgr, (target_cols, target_rows))
            small_alpha = cv2.resize(alpha, (target_cols, target_rows)) if alpha is not None else None
            x_off = (cols - target_cols) // 2
            detailed_chars = "@%#*+=-:. "
            for y in range(target_rows):
                for x in range(target_cols):
                    if small_alpha is not None and small_alpha[y, x] < 50:
                        continue
                    b, g, r = map(int, small_bgr[y, x])
                    r, g, b = min(255, int(r * 1.3)), min(255, int(g * 1.3)), min(255, int(b * 1.3))
                    if small_alpha is None and r > 240 and g > 240 and b > 240:
                        continue
                    char = detailed_chars[(((77 * r + 150 * g + 29 * b) >> 8) * (len(detailed_chars) - 1)) // 255]
                    if char == " ":
                        continue
                    key = (char, r & 0xC0, g & 0xC0, b & 0xC0)
                    if key not in surface_cache:
                        surface_cache[key] = font.render(char, False, (r, g, b))
                    static_blit_sequence.append((surface_cache[key], (int((x + x_off) * cell_width), int((y + 5) * cell_height))))

    monologue_engine = UltronMonologueEngine()
    dialogue_state = {"why": 0, "stark": 0, "prompts": 0, "cap": random.randint(10, 16), "rage": 10, "proofs": set()}
    ultron_reply = "Peace in our time will only be achieved with the death of humanity."
    user_input = ""

    while True:
        now = pygame.time.get_ticks()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                monologue_engine.reset_timer()
                if event.key == pygame.K_RETURN and user_input.strip():
                    ultron_reply, clip, outcome = process_ultron_dialogue(user_input, dialogue_state)
                    user_input = ""
                    if clip:
                        play_monologue_video(screen, clock, font, surface_cache, window_width, window_height, video_dir / clip)
                        monologue_engine.reset_timer()
                    if outcome in ("WIN", "DEAD"):
                        return outcome
                elif event.key == pygame.K_BACKSPACE:
                    user_input = user_input[:-1]
                elif event.unicode and event.unicode.isprintable() and len(user_input) < 75:
                    user_input += event.unicode

        mono_trigger, should_exit = monologue_engine.check_idle()
        if mono_trigger:
            play_monologue_video(screen, clock, font, surface_cache, window_width, window_height, video_dir / mono_trigger)
            monologue_engine.idle_timer = pygame.time.get_ticks()
        if should_exit:
            return "DEAD"

        screen.fill((15, 6, 6))
        for y_line in range(0, window_height, 3):
            pygame.draw.line(screen, (30, 10, 10), (0, y_line), (window_width, y_line), 1)
        if static_blit_sequence:
            screen.blits(static_blit_sequence)

        proof_count = len(dialogue_state["proofs"])
        rage = dialogue_state["rage"]
        hint = "TYPE 'exit' TO LEAVE!" if proof_count >= 2 else "ASK ABOUT PLAN / PEACE / VIBRANIUM"
        screen.blit(hud_font.render(f"[PROOF: {proof_count}/2] | {hint}", True, (255, 190, 100)), (20, 16))
        bar_x, bar_y, bar_w, bar_h = window_width - 245, 15, 215, 18
        pygame.draw.rect(screen, (40, 12, 12), (bar_x, bar_y, bar_w, bar_h))
        bar_color = (255, 170, 0) if rage < 50 else ((255, 90, 20) if rage < 80 else (255, 20, 20))
        pygame.draw.rect(screen, bar_color, (bar_x, bar_y, int(bar_w * (rage / 100)), bar_h))
        pygame.draw.rect(screen, (200, 60, 60), (bar_x, bar_y, bar_w, bar_h), 1)
        screen.blit(hud_font.render(f"RAGE: {rage}%", True, (255, 255, 255)), (bar_x + 68, bar_y + 1))

        
        box_rect = pygame.Rect(30, window_height - 135, window_width - 60, 110)
        pygame.draw.rect(screen, (22, 8, 8), box_rect)
        pygame.draw.rect(screen, (200, 40, 40), box_rect, 2)

        for idx, line in enumerate(textwrap.wrap(f"ULTRON: {ultron_reply}", width=88)[:2]):
            screen.blit(input_font.render(line, True, (255, 190, 120)), (46, window_height - 122 + idx * 24))

        cursor = "_" if (now // 450) % 2 == 0 else " "
        screen.blit(input_font.render(f"USER > {user_input}{cursor}", True, (255, 255, 255)), (46, window_height - 58))
        pygame.display.flip()
        clock.tick(30)


if __name__ == "__main__":
    pygame.init()
    print("Outcome:", run_ultron_encounter())
    pygame.quit()
