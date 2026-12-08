import random
from pathlib import Path
import pygame


class UltronMonologueEngine:
    def __init__(self):
        self.idle_timer = pygame.time.get_ticks()
        self.idle_count = 0
        self.base_dir = Path(__file__).resolve().parent
        self.video_dir = self.base_dir / "Assets" / "video"

    def reset_timer(self):
        self.idle_timer = pygame.time.get_ticks()
        self.idle_count = 0

    def check_idle(self):
        current_time = pygame.time.get_ticks()
        elapsed_seconds = (current_time - self.idle_timer) / 1000.0

        if elapsed_seconds >= 20.0:
            self.idle_timer = current_time

            if self.idle_count == 0:
                self.idle_count = 1
                monologues = [
                    "beautiful_mono-1.mp4",
                    "meteor_mono-1.mp4",
                    "war_mono-1.mp4",
                    "ask_noah-1.mp4",
                ]
                return random.choice(monologues), False

            elif self.idle_count == 1:
                self.idle_count = 2
                return "sigh_laser-1.mp4", True

        return None, False

    def test_play_monologue(self, choice_index=0):
        monologues = [
            "beautiful_mono-1.mp4",
            "meteor_mono-1.mp4",
            "war_mono-1.mp4",
            "ask_noah-1.mp4",
        ]
        return monologues[choice_index % len(monologues)]

