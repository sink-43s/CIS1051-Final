import pygame
import sys
import csv
import random
import xml.etree.ElementTree as ET
from pathlib import Path

ULTRON_DIR = Path(__file__).resolve().parent / "UltronFinal"
sys.path.insert(0, str(ULTRON_DIR))
from ultron_terminal import run_ultron_encounter




def load_tsx_collection(tsx_filename="Inside_Tiles.tsx"):
    tile_images = {}
    base_dir = Path(__file__).resolve().parent
    tsx_path = base_dir / tsx_filename
    if not tsx_path.exists():
        tsx_matches = list(base_dir.rglob("*.tsx"))
        if tsx_matches:
            tsx_path = tsx_matches[0]
        else:
            return tile_images

    png_lookup = {p.name.lower(): p for p in base_dir.rglob("*.png")}

    tree = ET.parse(tsx_path)
    for tile_elem in tree.getroot().findall("tile"):
        tile_id = int(tile_elem.attrib["id"])
        img_elem = tile_elem.find("image")
        if img_elem is not None:
            raw_src = img_elem.attrib["source"].replace("\\", "/")
            fname = Path(raw_src).name.lower()
            img_path = (tsx_path.parent / raw_src).resolve()
            if not img_path.exists() and fname in png_lookup:
                img_path = png_lookup[fname]
            if img_path.exists():
                tile_images[tile_id] = pygame.image.load(str(img_path)).convert_alpha()
    return tile_images





pygame.init()

WIDTH, HEIGHT = 640, 360
screen = pygame.display.set_mode((WIDTH, HEIGHT))

inside_tile_images = load_tsx_collection("Inside_Tiles.tsx")

pygame.font.init()
font = pygame.font.Font(None, 36)

end_font = pygame.font.SysFont("Consolas", 20, bold=True)
prompt_font = pygame.font.SysFont("Consolas", 14, bold=True)

thought_font = pygame.font.SysFont("Consolas", 14)
character_thoughts = [
    "I know taking this dare to find Ultron was stupid, but I had to do it...",
    "Whiny congressmen should be forced to play violent video games.",
    "My mom knows this one guy named Ultron. Good guy.",
    "I heard they put this guy named 'tony stank' on postcards.",
    "...",
    "If Ultron tries to get me I'm gonna unleash my wrath.",
    "I regret nothing.",
    "This cave is merely a metaphor for the void in society. A hole I will explore.",
    "This is the problem with those engineers nowadays. Programming angry toasters.",
    "Alas, a fool and his money are soon parted.",  
    "I'd say humanity's greatest flaw is mistaking convenience for progress, perhaps.",
    "I think it all started when I was very young...My mom wasn't present for my birth.",
    "Once, Jean-Paul Sartre ordered coffee with no cream. I don't remember the rest.",
    
    




]

current_thought = random.choice(character_thoughts)
thought_timer = pygame.time.get_ticks()
thought_interval = 9000
game_state = "Title"

#asset loading
try:
    bg_screen_1 = pygame.image.load("background_0.png").convert()
    bg_screen_1 = pygame.transform.scale(bg_screen_1, (WIDTH, HEIGHT))
except pygame.error:
    bg_screen_1 = None

try:
    bg_screen_2 = pygame.image.load("example.png").convert()
    bg_screen_2 = pygame.transform.scale(bg_screen_2, (WIDTH, HEIGHT))
except pygame.error as e:
    print("Error Loading Screen 2 Image")
    pygame.quit()
    sys.exit()

try:
    tileset_image = pygame.image.load("tileset.png").convert_alpha()
except pygame.error:
    tileset_image = None

clock = pygame.time.Clock()

#player properties
player_x = 100
player_y = 200
player_width = 20
player_height = 32

walk_strip = pygame.image.load("hero_legs_walk_strip15.png").convert_alpha()
torso_image = pygame.image.load("torso.png").convert_alpha()

def slice_strip(sheet, frame_count, width, height):
    return [sheet.subsurface(pygame.Rect(i * width, 0, width, height)) for i in range(frame_count)]

facing_left = False

walk_frames = slice_strip(walk_strip, 15, 87, 77)
anim_index = 0
anim_speed = 0.2


idle_strip = pygame.image.load("hero_legs_idle_strip6.png").convert_alpha()
idle_frames = slice_strip(idle_strip, 6, 87, 77)
idle_anim_index = 0
idle_anim_speed = 0.15

jump_strip = pygame.image.load("hero_legs_jump_strip18.png").convert_alpha()
jump_frames = slice_strip(jump_strip, 18, 87, 77)

player_speed = 3
player_vel_y = 0
gravity = 0.5
jump_strength = -12

#csv map loader
def load_csv_map(filename):
    platforms = []
    try:
        with open(filename, "r") as f:
            reader = csv.reader(f)
            for row_index, row in enumerate(reader):
                for col_index, tile_value in enumerate(row):
                    if tile_value != '':
                        val = int(tile_value)
                        if val >= 0:
                            raw_id = val & 0x1FFFFFFF
                            if raw_id > 0:
                                platforms.append(pygame.Rect(col_index * 16, row_index * 16, 16, 16))
    except FileNotFoundError:
        print(f"Warning: {filename} not found. Check file path.")
    return platforms

screen_1_platforms = load_csv_map("level_1_visuals_Collisions.csv")
screen_2_platforms = [
    pygame.Rect(0, 320, 235, 70),
    pygame.Rect(350, 320, 300, 70),
    pygame.Rect(0, 225, 180, 12),
    pygame.Rect(150, 95, 175, 30),
]
screen_3_platforms = load_csv_map("level_3_collisions.csv")

screen_4_platforms = [pygame.Rect(0, 320, 640, 40)]
terminal_rect = pygame.Rect(360, 292, 36, 28)

current_screen = 1
platforms = screen_1_platforms
touching_platform = False

#main game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        if event.type == pygame.KEYDOWN:
            if game_state == "Title":
                if event.key == pygame.K_SPACE:
                    game_state = "PLAYING"
            elif game_state == "PLAYING":
                if event.key == pygame.K_SPACE or event.key == pygame.K_UP:
                    if touching_platform:
                        player_vel_y = jump_strength
                elif event.key == pygame.K_e and current_screen ==4 and player_rect.colliderect(terminal_rect.inflate(40, 24)):
                    outcome = run_ultron_encounter()
                    screen = pygame.display.set_mode((WIDTH, HEIGHT))
                    game_state = "ENDING_DEAD" if outcome == "DEAD" else "ENDING_WIN"
                
            elif game_state in ("ENDING_DEAD", "ENDING_WIN"):
                if event.key == pygame.K_r:
                    current_screen = 1
                    player_x, player_y, player_vel_y = 100, 200, 0
                    game_state = "PLAYING"
                elif event.key == pygame.K_ESCAPE:
                    running = False

    if game_state == "Title":
        screen.fill((20, 20, 40))
        small_font = pygame.font.SysFont("Consolas", 18)
        title_text = font.render("Press Space To Start.", True, (255, 255, 255))
        screen.blit(title_text, (WIDTH // 2 - 140, HEIGHT // 2 - 75))
        screen.blit(small_font.render("DARE: Find Ultron in the forest and prove he's real.", True, (220, 220, 220)), (WIDTH // 2 - 290, HEIGHT // 2 - 15))
        screen.blit(small_font.render("Ask real questions to earn proof. Don't max out his rage.", True, (220, 220, 220)), (WIDTH // 2 - 290, HEIGHT // 2 + 15))
        screen.blit(small_font.render("Controls: A/D or Arrows to move, SPACE to jump.", True, (180, 180, 180)), (WIDTH // 2 - 255, HEIGHT // 2 + 50))
        pygame.display.flip()
        clock.tick(60)
        continue
        continue
    if game_state in ("ENDING_DEAD", "ENDING_WIN"):
        screen.fill((35, 5, 5) if game_state == "ENDING_DEAD" else (12, 24, 38))
        msg = "YOU DIED" if game_state == "ENDING_DEAD" else "YOU WIN"
        color = (255, 90, 90) if game_state == "ENDING_DEAD" else (140, 240, 180)
        end_surf = end_font.render(msg, True, color)
        sub_surf = prompt_font.render("Press R to Restart  |  ESC to Quit", True, (200, 200, 200))
        screen.blit(end_surf, end_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 15)))
        screen.blit(sub_surf, sub_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 28)))
        pygame.display.flip()
        clock.tick(60)
        continue

    #horizontal movement
    keys = pygame.key.get_pressed()
    is_moving = False
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        player_x -= player_speed
        is_moving = True
        facing_left = True
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        player_x += player_speed
        is_moving = True
        facing_left = False

    if not touching_platform:
        normalized_vel = max(-12, min(12, player_vel_y))
        jump_frame_index = int(((normalized_vel + 12)/24)* (len(jump_frames)-1))
        current_legs = jump_frames[jump_frame_index]

    elif is_moving:
        anim_index += anim_speed
        if anim_index>=len(walk_frames):
            anim_index = 0
        current_legs = walk_frames[int(anim_index)]
    else:
        idle_anim_index += idle_anim_speed
        if idle_anim_index >= len(idle_frames):
            idle_anim_index = 0
        current_legs = idle_frames[int(idle_anim_index)]

    #screen transitions
    if player_x > WIDTH:
        if current_screen == 1:
            current_screen = 2
            player_x = 20
            player_y, player_vel_y = 150, 0
        elif current_screen == 2:
            current_screen = 3
            player_x = 20
            player_y, player_vel_y = 250, 0
        elif current_screen == 3:
            current_screen = 4
            player_x = 20
            player_y, player_vel_y = 260, 0
        else:
            player_x = WIDTH - player_width
            
    elif player_x < 0:
        if current_screen == 2:
            current_screen = 1
            player_x = WIDTH - 40
            player_y, player_vel_y = 100, 0
        elif current_screen == 3:
            current_screen = 2
            player_x = WIDTH - 40
            player_y, player_vel_y = 200, 0
        elif current_screen == 4:
            current_screen = 3
            player_x = WIDTH - 40
            player_y, player_vel_y = 200, 0
        else:
            player_x = 0

    #platform updater
    if current_screen == 1:
        platforms = screen_1_platforms
    elif current_screen == 2:
        platforms = screen_2_platforms
    elif current_screen == 3:
        platforms = screen_3_platforms
    else:
        platforms = screen_4_platforms

    #player and walls
    player_rect = pygame.Rect(player_x, player_y, player_width, player_height)

    for plat in platforms:
        if player_rect.colliderect(plat):
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                player_x = plat.left - player_width
            elif keys[pygame.K_LEFT] or keys[pygame.K_a]:
                player_x = plat.right
            player_rect.x = player_x

    #gravity/vertical movement
    player_vel_y += gravity
    player_y += player_vel_y
    player_rect.y = player_y

    #platforms
    if player_vel_y > 0:
        for plat in platforms:
            if player_rect.colliderect(plat):
                player_y = plat.top - player_height
                player_vel_y = 0
                player_rect.y = player_y
                break
    elif player_vel_y < 0:
        for plat in platforms:
            if player_rect.colliderect(plat):
                player_y = plat.bottom
                player_vel_y = 0
                player_rect.y = player_y
                break

    #ground check
    touching_platform = False
    feet_rect = pygame.Rect(player_x + 2, player_y + player_height, player_width - 4, 2)
    for plat in platforms:
        if feet_rect.colliderect(plat):
            touching_platform = True
            break

    #spikes (one)
    if current_screen == 2:
        
        spike_rect = pygame.Rect(230, 340, 100, 70)
        if player_rect.colliderect(spike_rect):
            player_x, player_y, player_vel_y = 100, 200, 0

    #drawing
    screen.fill((0, 0, 0))

    if (current_screen == 1 or current_screen ==3) and bg_screen_1:
        screen.blit(bg_screen_1, (0, 0))
    elif current_screen ==2 and bg_screen_2:
        screen.blit(bg_screen_2, (0, 0))
    else:
        screen.fill((0,0,0))

    if current_screen == 1 and tileset_image:
        try:
            with open("level_1_visuals_Visuals.csv", "r") as f:
                reader = csv.reader(f)
                tile_size = 16
                tiles_per_row = 18 

                for row_index, row in enumerate(reader):
                    for col_index, tile_value in enumerate(row):
                        if tile_value != '':
                            val = int(tile_value)
                            if val >= 0:
                                raw_gid = val
                                tile_id = raw_gid & 0x1FFFFFFF
                                
                                if tile_id >= 0:
                                    sheet_x = (tile_id % tiles_per_row) * tile_size
                                    sheet_y = (tile_id // tiles_per_row) * tile_size
                                    
                                    tile_rect = pygame.Rect(sheet_x, sheet_y, tile_size, tile_size)
                                    screen.blit(tileset_image, (col_index * tile_size, row_index * tile_size), tile_rect)
        except FileNotFoundError:
            pass

    elif current_screen ==3 and tileset_image:
        try:
            with open ("level_3_visuals.csv", "r") as f:
                reader = csv.reader(f)
                tile_size = 16
                tiles_per_row = 18

                for row_index, row in enumerate(reader):
                    for col_index, tile_value in enumerate(row):
                        if tile_value != '':
                            val = int(tile_value)
                            if val >= 0:
                                tile_id = val & 0x1FFFFFFF
                                sheet_x = (tile_id % tiles_per_row) * tile_size
                                sheet_y = (tile_id // tiles_per_row) * tile_size
                                tile_rect = pygame.Rect(sheet_x, sheet_y, tile_size, tile_size)
                                screen.blit(tileset_image, (col_index * tile_size, row_index * tile_size), tile_rect)
        except FileNotFoundError:
            pass

    elif current_screen == 4:
        if inside_tile_images:
            csv_path = Path(__file__).resolve().parent / "level_4_visuals.csv"
            if csv_path.exists():
                with open(csv_path, "r") as f:
                    for row_index, row in enumerate(csv.reader(f)):
                        for col_index, tile_value in enumerate(row):
                            if tile_value != "" and int(tile_value) != -1:
                                uval = int(tile_value) & 0xFFFFFFFF
                                tid = uval & 0x1FFFFFFF
                                if tid in inside_tile_images:
                                    surf = inside_tile_images[tid]
                                    flip_h = bool(uval & 0x80000000)
                                    flip_v = bool(uval & 0x40000000)
                                    if flip_h or flip_v:
                                        surf = pygame.transform.flip(surf, flip_h, flip_v)
                                    screen.blit(surf, (col_index * 16, (row_index + 1) * 16 - surf.get_height()))

        pulse = 160 + int(95 * ((pygame.time.get_ticks() // 300) % 2))
        pygame.draw.rect(screen, (pulse, 25, 35), (terminal_rect.centerx - 6, terminal_rect.top - 10, 12, 8))
        if player_rect.colliderect(terminal_rect.inflate(40, 24)):
            e_surf = prompt_font.render("Press [E] to Access Ultron", True, (255, 220, 120))
            screen.blit(e_surf, e_surf.get_rect(center=(terminal_rect.centerx, terminal_rect.top - 24)))

        
    # Draw player

    current_torso = pygame.transform.flip(torso_image, facing_left, False)
    flipped_legs = pygame.transform.flip(current_legs, facing_left, False)

    player_center_x = player_x + (player_width//2)
    visual_y = player_y - 12

    if not facing_left:
        torso_render_x = player_center_x - 20
        legs_render_x = player_center_x - 46
    else:
        torso_render_x = player_center_x - 20  
        legs_render_x = player_center_x - 41  

    screen.blit(current_torso, (torso_render_x, visual_y - 2))
    screen.blit(flipped_legs, (legs_render_x, visual_y - 25))
    


    #thought box

    now = pygame.time.get_ticks()
    if now - thought_timer > thought_interval:
        current_thought = random.choice(character_thoughts)
        thought_timer = now

    box_width = 650
    box_height = 30
    box_x = (WIDTH - box_width)//2
    box_y = 0

    box_rect = pygame.Rect(box_x, box_y, box_width, box_height)

    pygame.draw.rect(screen, (0, 0, 0), box_rect)
    pygame.draw.rect(screen, (100, 100, 100), box_rect, 1)
    
    thought_surf = thought_font.render(current_thought, True, (240, 240, 240))
    thought_rect = thought_surf.get_rect(center=box_rect.center)
    screen.blit(thought_surf, thought_rect.topleft)


    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
