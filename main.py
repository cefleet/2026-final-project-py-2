import pygame
import sys
from classes.ingredient_button import IngredientButton
from classes.cauldron import Cauldron
from classes.game import Game

# Constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Ingredient colors
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
PURPLE = (128, 0, 128)
CYAN = (0, 255, 255)
YELLOW = (255, 255, 0)
DARK_RED = (128, 0, 0)
DARK_BLUE = (0, 0, 128)
DARK_GREEN = (0, 128, 0)

COLOR_NAMES = {
    RED: "Red",
    BLUE: "Blue",
    GREEN: "Green",
    PURPLE: "Purple",
    CYAN: "Cyan",
    YELLOW: "Yellow",
    DARK_RED: "Dark Red",
    DARK_BLUE: "Dark Blue",
    DARK_GREEN: "Dark Green"
}

def mix_colors(ingredients):
    if not ingredients:
        return WHITE
    if len(ingredients) == 1:
        return ingredients[0]
    if len(ingredients) == 2:
        a, b = ingredients
        if a == b:
            if a == RED:
                return DARK_RED
            if a == BLUE:
                return DARK_BLUE
            if a == GREEN:
                return DARK_GREEN
        if (a, b) in [(RED, BLUE), (BLUE, RED)]:
            return PURPLE
        if (a, b) in [(BLUE, GREEN), (GREEN, BLUE)]:
            return CYAN
        if (a, b) in [(RED, GREEN), (GREEN, RED)]:
            return YELLOW
    r = sum(c[0] for c in ingredients) // len(ingredients)
    g = sum(c[1] for c in ingredients) // len(ingredients)
    b = sum(c[2] for c in ingredients) // len(ingredients)
    return (r, g, b)

if __name__ == "__main__":
    Game(WINDOW_WIDTH, WINDOW_HEIGHT, COLOR_NAMES, RED, BLUE, GREEN, PURPLE, CYAN, YELLOW, DARK_RED, DARK_BLUE, DARK_GREEN, WHITE, BLACK, mix_colors).run()
