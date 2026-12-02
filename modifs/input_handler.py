import pygame

# Correspondance touche -> action pour chaque joueur (consignes de l'énoncé).
# J1 : ZQSD (AZERTY) ou WASD (QWERTY), Espace pour l'objet.
# J2 : flèches, Entrée pour l'objet.
P1_INPUTS = {
    pygame.K_z: "accelerate", pygame.K_w: "accelerate",
    pygame.K_s: "decelerate",
    pygame.K_q: "turn_left", pygame.K_a: "turn_left",
    pygame.K_d: "turn_right",
    pygame.K_SPACE: "objet",
}
P2_INPUTS = {
    pygame.K_UP: "accelerate", pygame.K_DOWN: "decelerate",
    pygame.K_LEFT: "turn_left", pygame.K_RIGHT: "turn_right",
    pygame.K_RETURN: "objet", pygame.K_KP_ENTER: "objet",
}


class InputHandler:
    """Traduit les touches enfoncées d'un joueur en actions de jeu."""

    def __init__(self, mapping: dict[int, str]):
        self.mapping = mapping

    def get_inputs(self) -> dict[str, bool]:
        """Renvoie, pour chaque action du joueur, si une de ses touches est enfoncée."""
        keys = pygame.key.get_pressed()
        actions = {action: False for action in self.mapping.values()}
        for key, action in self.mapping.items():
            if keys[key]:
                actions[action] = True
        return actions
