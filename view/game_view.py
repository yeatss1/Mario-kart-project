import pygame
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, TILE_SIZE,
    COLOR_BG, COLOR_TEXT, COLOR_ACCENT, COLOR_PANEL, COLOR_PANEL_BORDER,
    GameState
)
from model.game_model import GameModel
from model.levels import CIRCUITS, TERRAINS


class GameView:

    PREVIEW_SIZE = (240, 180)

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.font = pygame.font.SysFont("Arial", 24)
        self.font_petit = pygame.font.SysFont("Arial", 18)
        self.circuit_previews = [
            self._build_preview(circuit["plan"]) for circuit in CIRCUITS
        ]

    def _build_preview(self, plan: list[str]) -> pygame.Surface:
        layout = pygame.Surface((len(plan[0]), len(plan))) # Crée une surface pour ecrire
        for row, line in enumerate(plan):
            for col, letter in enumerate(line):
                layout.set_at((col, row), TERRAINS[letter].color) # Recupere l'index + lettre -> map terrain

        bounds = pygame.Rect((0, 0), self.PREVIEW_SIZE)
        size = layout.get_rect().fit(bounds).size
        return pygame.transform.scale(layout, size)

    def draw(self, model: GameModel) -> None:
        self.screen.fill(COLOR_BG)
        if model.state == GameState.MENU:
            self._draw_menu(model)
        elif model.state == GameState.MENU_JEU:
            self._draw_menu_jeu(model)
        elif model.state == GameState.RACING:
            self._draw_racing(model)
        elif model.state == GameState.WIN:
            self._draw_win(model)
        pygame.display.flip()

    def _draw_menu(self, model: GameModel) -> None:
        cx = WINDOW_WIDTH // 2

        title_surf = self.font.render(
            "Jeu de course 2D", True, COLOR_ACCENT)
        self.screen.blit(title_surf, title_surf.get_rect(center=(cx, 160)))

        options = [("JOUER (Enter)", GameState.RACING),
                   ("QUITTER (Escape)", None)]
        for i, (label, _) in enumerate(options):
            y = 320 + i * 80
            rect = pygame.Rect(cx - 140, y - 25, 280, 50)
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER,
                             rect, 2, border_radius=8)
            text_surf = self.font.render(
                label, True, COLOR_ACCENT if i == 0 else COLOR_TEXT)
            self.screen.blit(text_surf, text_surf.get_rect(center=rect.center))

    def _draw_menu_jeu(self, model : GameModel):
        cx = WINDOW_WIDTH // 2
        title = self.font.render("Choisissez un circuit", True, COLOR_ACCENT)
        self.screen.blit(title, title.get_rect(center=(cx, 100)))
        title = self.font_petit.render("Utilisez les fleches directionelles pour choisir une map", True, COLOR_ACCENT)
        self.screen.blit(title, title.get_rect(center=(cx, 135)))

        gap = 30
        btn_w, btn_h = self.PREVIEW_SIZE
        count = len(self.circuit_previews)
        x0 = (WINDOW_WIDTH - count * btn_w - (count - 1) * gap) // 2

        for i, preview in enumerate(self.circuit_previews):
            selected = (i == model.selected)
            rect = pygame.Rect(x0 + i * (btn_w + gap), 0, btn_w, btn_h)
            rect.centery = WINDOW_HEIGHT // 2

            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
            self.screen.blit(preview, preview.get_rect(center=rect.center))
            pygame.draw.rect(self.screen,
                             COLOR_ACCENT if selected else COLOR_PANEL_BORDER,
                             rect, 4 if selected else 2)

            text_surf = self.font.render(
                f"CIRCUIT {i + 1}", True, COLOR_ACCENT if selected else COLOR_TEXT)
            text_rect = text_surf.get_rect(center=rect.center)
            pygame.draw.rect(self.screen, COLOR_PANEL, text_rect.inflate(16, 6), border_radius=6)
            self.screen.blit(text_surf, text_rect)

    def _draw_racing(self, model: GameModel) -> None:
        
        if model.circuit is None or model.cars is None:
            return

        for row_idx, row in enumerate(model.circuit.grid):
            for col_idx, tile in enumerate(row):
                sprite = tile.get_sprite(TILE_SIZE)
                self.screen.blit(
                    sprite, (col_idx * TILE_SIZE, row_idx * TILE_SIZE))

        for car in model.cars:
            surf, rect = car.get_rotated_car()
            self.screen.blit(surf, rect)

        for i, car in enumerate(model.cars):
            text = self.font.render(f"Joueur {i + 1} : Tour {car.tours}/{3}", True, car.color)
            pos = (850, 30*i)
            fond = text.get_rect(topleft=pos).inflate(16, 8)
            pygame.draw.rect(self.screen, COLOR_PANEL, fond, border_radius=6)
            self.screen.blit(text, pos)

    def _draw_win(self, model: GameModel) -> None:
        cx, cy = self.screen.get_rect().center

        titre = self.font.render(f"Le joueur {model.winner.color} a gagné !", True, COLOR_ACCENT)
        self.screen.blit(titre, titre.get_rect(center=(cx, cy)))

        aide = self.font_petit.render("Entrée pour choisir un circuit", True, COLOR_TEXT)
        self.screen.blit(aide, aide.get_rect(center=(cx, cy + 40)))