import pygame

class Cauldron:
    def __init__(self, rect):
        self.rect = rect
        self.ingredients = []

    def add_ingredient(self, color):
        self.ingredients.append(color)

    def reset(self):
        self.ingredients = []

    def get_mixture_color(self, mix_colors):
        return mix_colors(self.ingredients)

    def draw(self, surface, color):
        pygame.draw.ellipse(surface, color, self.rect)
        pygame.draw.ellipse(surface, (0, 0, 0), self.rect, 3)
