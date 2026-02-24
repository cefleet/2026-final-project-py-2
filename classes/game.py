import pygame
import sys
from classes.ingredient_button import IngredientButton
from classes.cauldron import Cauldron
from classes.Button import Button
class Game:
    def __init__(self, WINDOW_WIDTH, WINDOW_HEIGHT, COLOR_NAMES, RED, BLUE, GREEN, PURPLE, CYAN, YELLOW, DARK_RED, DARK_BLUE, DARK_GREEN, WHITE, BLACK, mix_colors):
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Potion Mixing Puzzle")
        self.font = pygame.font.SysFont(None, 36)
        self.small_font = pygame.font.SysFont(None, 28)
        self.clock = pygame.time.Clock()
        self.accept_button = Button((600, 500, 120, 50), (200, 200, 200), "Accept", self.font)
        self.restart_button = Button((80, 500, 120, 50), (200, 200, 200), "Restart", self.font)
        self.buttons = [
            IngredientButton(RED, pygame.Rect(100, 450, 120, 60)),
            IngredientButton(BLUE, pygame.Rect(340, 450, 120, 60)),
            IngredientButton(GREEN, pygame.Rect(580, 450, 120, 60))
        ]
        self.cauldron = Cauldron(pygame.Rect(300, 200, 200, 120))
        self.requested_color = PURPLE
        self.request_text = "Make Purple Potion"
        self.message = ""
        self.COLOR_NAMES = COLOR_NAMES
        self.WHITE = WHITE
        self.BLACK = BLACK
        self.mix_colors = mix_colors

    def draw_ui(self):
        self.screen.fill(self.WHITE)

        self.accept_button.draw(self.screen)
        self.restart_button.draw(self.screen)

        request_surf = self.font.render(self.request_text, True, self.BLACK)
        self.screen.blit(request_surf, (self.screen.get_width()//2 - request_surf.get_width()//2, 30))
        for btn in self.buttons:
            btn.draw(self.screen)
            name = self.COLOR_NAMES[btn.color]
            text_surf = self.small_font.render(name, True, self.BLACK)
            self.screen.blit(text_surf, (btn.rect.x + btn.rect.width//2 - text_surf.get_width()//2, btn.rect.y + btn.rect.height + 5))
        mixture_color = self.cauldron.get_mixture_color(self.mix_colors)
        self.cauldron.draw(self.screen, mixture_color)
        mixture_name = self.COLOR_NAMES.get(mixture_color, "Unknown")
        mixture_surf = self.small_font.render(f"Mixture: {mixture_name}", True, self.BLACK)
        self.screen.blit(mixture_surf, (self.screen.get_width()//2 - mixture_surf.get_width()//2, 340))
        if self.message:
            msg_surf = self.font.render(self.message, True, self.BLACK)
            self.screen.blit(msg_surf, (self.screen.get_width()//2 - msg_surf.get_width()//2, 380))
        pygame.display.flip()

    def handle_click(self, pos):
        for btn in self.buttons:
            if btn.is_clicked(pos):
                self.cauldron.add_ingredient(btn.color)
                self.message = ""

    def check_recipe(self):
        mixture = self.cauldron.get_mixture_color(self.mix_colors)
        if mixture == self.requested_color:
            self.message = "Success!"
        else:
            self.message = "Failure!"
        self.cauldron.reset()

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    self.handle_click(event.pos)
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        self.check_recipe()
            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = event.pos
                if self.accept_button.is_clicked(pos):
                    self.check_recipe()
                if self.restart_button.is_clicked(pos):
                    self.cauldron.reset()
            self.draw_ui()
            self.clock.tick(60)
