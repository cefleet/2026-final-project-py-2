import pygame

class IngredientButton:
    def __init__(self, color, rect):
        self.color = color
        self.rect = rect

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)
        pygame.draw.rect(surface, (0, 0, 0), self.rect, 2)

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)
