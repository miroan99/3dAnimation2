import pygame

from app import config
from app.utils.text import draw_gl_text


class HUD:
    def __init__(self):
        self._font = pygame.font.SysFont("consolas", 20)

    def draw(self, rotation_mode: int, shift_depth: float):
        mode_name = config.MODE_NAMES[rotation_mode]
        line1 = f"Rotating: {mode_name}"
        line2 = f"Shift depth: {shift_depth:.2f}"

        draw_gl_text(self._font, line1, 20, 18)
        draw_gl_text(self._font, line2, 20, 42)
