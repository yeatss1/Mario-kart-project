import pygame
from constants import TILE_SIZE


class RoadTile:

    color = (80, 80, 90)
    facteur_max = 1 # Facteur vitesse max
    grip = 1  # Facteur adhérence 
    kill = 0 
    
    def __init__(self, col: int, row: int):
        self.col = col
        self.row = row
        self.sprite: pygame.Surface | None = None


    def get_sprite(self, tile_size: int = TILE_SIZE) -> pygame.Surface:
        if self.sprite and self.sprite.get_width() == tile_size:
            return self.sprite
        surface = pygame.Surface((tile_size, tile_size))
        surface.fill(self.color)
        #pygame.draw.rect(surface, (60, 60, 70), surface.get_rect(), 1) Removed tile grid

        self.sprite = surface
        return self.sprite

class GrassTile(RoadTile):

    color = (50, 150, 50)
    facteur_max = 0.9

class DirtTile(RoadTile):

    color = (88,41,0) # Marron
    facteur_max = 0.85
    grip = 0.8

class IceTile(RoadTile):

    color = (208, 241, 247) # Bleu ciel / glace "Wind" #D0F1F7
    grip = 0.25
    facteur_max = 1.05

class LavaTile(RoadTile):

    color = (228, 34, 23)
    kill = 1

class StartTile(RoadTile):
    color = (255, 255, 0) # Jaune

class CPT(RoadTile): #Checkpoint Tile 

    color = (255,182,193) # Rose clair 

class BoostTile(RoadTile):

    color = (255,92,0) # Neon Orange
    facteur_max = 1.75 # Boost de vitesse 

class ObjetTile(RoadTile):

    color = (57, 255, 20) # Vert electrique pour les blocs d'objet
    objet = True 

# class BananaTile(RoadTile): à mediter sur comment implementer cet item 

#     color = (255, 255, 50) # Jaune façon faut que je reverifie
#     facteur_max = 0.3 # Slow