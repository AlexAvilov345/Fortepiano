from pygame import *
from settings import *

def draw_key_effect(screen, rect, is_pressed = False):
    base_color = BLACK if not is_pressed else BLUE
    border_color = BLUE

    draw.rect(screen, base_color, rect, border_radius = 5)
    draw.rect(screen, border_color, rect, 3, border_radius = 5)
