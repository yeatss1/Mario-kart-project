import pygame

# Dico lien entre input et action pour les deux joueurs au lieu séparemment


P1_INPUTS = {
    pygame.K_UP: "accelerate", pygame.K_DOWN: "decelerate",
    pygame.K_LEFT: "turn_left", pygame.K_RIGHT: "turn_right",
    pygame.K_ESCAPE : "echap",
    pygame.K_RCTRL : "objet",
}
P2_INPUTS = {
    pygame.K_z: "accelerate", pygame.K_s: "decelerate",
    pygame.K_q: "turn_left", pygame.K_d: "turn_right",
    pygame.K_ESCAPE : "echap",
    pygame.K_a : "objet",
    
}
class InputHandler:
    """Traduit les touches enfoncées en action"""

    def __init__(self, dico_input):
        self.mapping = dico_input

    def get_inputs(self) -> dict:
        """Renvoie si une des touches est enfoncée pr chaques actions"""
        keys = pygame.key.get_pressed()
        p = {action: False for action in self.mapping.values()}

        for key, action in self.mapping.items():
            if keys[key]:
                p[action] = True
        return p
