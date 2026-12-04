import pygame
from constants import TILE_SIZE


class RoadTile: # 32x32 px 
    """Classe principale, block route"""
    color = (80, 80, 90)
    facteur_max = 1     #Facteur vitesse max
    grip = 1            #Facteur adhérence
    lim_drift = 0.28     #Charge latérale à partir de laquelle la voiture derape
    slide_friction = 0.025 
    kill = 0           
    pixels = []         
    taille_pixel = 3

    
    def __init__(self, col: int, row: int):
        self.col = col
        self.row = row
        self.sprite: pygame.Surface | None = None


    def get_sprite(self, tile_size: int = TILE_SIZE) -> pygame.Surface:
        if self.sprite and self.sprite.get_width() == tile_size:
            return self.sprite
        surface = pygame.Surface((tile_size, tile_size))
        surface.fill(self.color)
        for x,y, couleur in self.pixels:
            surface.fill(couleur, (x,y,self.taille_pixel,self.taille_pixel)) # va remplir les pixels (taille_pixel x taille_pixel) x,y de la couleur (on va embellir les tiles :p )
            # de base j'avais mis 3 partout, mais pour faire le damier pour le départ c'est pas pair donc pas pratique.

        self.sprite = surface
        return self.sprite

class GrassTile(RoadTile):

    color = (50, 150, 50)
    facteur_max = 0.5
    grip = 0.7
    lim_drift = 0.2
    slide_friction = 0.012
    
    pixels = [
    (25, 25, (72, 178, 66)), # vert clair
    (6, 10, (72, 178, 66)),
    (14, 4, (72, 178, 66)),
    (20, 18, (38, 125, 40)), # vert foncé
    (8, 24, (38, 125, 40)),
    (28, 8, (38, 125, 40)),
    ]

class DirtTile(RoadTile):

    color = (88,41,0) # Marron
    facteur_max = 0.3
    grip = 0.6
    lim_drift = 0.1
    slide_friction = 0.008

    pixels = [
    (8, 20, (120, 60, 0)), # Marron clair
    (10, 18, (120, 60, 0)), 
    (12, 16, (120, 60, 0)),
    (22, 10, (120, 60, 0)), 
    (24, 8, (120, 60, 0)),
    (25, 25, (211, 211, 211)), # GRIS clair
    (14, 4, (211, 211, 211)),
    ]


class RallyTile(RoadTile):
    """Block style piste de rally sableuse:
        - Dérapage presque constant, 
        - Grip correct pour simuler le comportement d'une voiture de rally 
        - Peu de friction"""
    color = (196, 160, 105) #Sableux
    facteur_max = 0.9
    grip = 0.8
    lim_drift = 0.1
    slide_friction = 0.008

    taille_pixel = 2  
    pixels = [
        #Grains foncés
        (3, 5, (168, 132, 82)),
        (11, 2, (168, 132, 82)),
        (19, 7, (168, 132, 82)),
        (27, 3, (168, 132, 82)),
        (6, 15, (168, 132, 82)),
        (15, 12, (168, 132, 82)),
        (24, 17, (168, 132, 82)),
        (2, 26, (168, 132, 82)),
        (13, 23, (168, 132, 82)),
        (21, 28, (168, 132, 82)),
        (29, 24, (168, 132, 82)),
        #Grains plus clair
        (8, 9, (222, 194, 145)),
        (17, 4, (222, 194, 145)),
        (26, 11, (222, 194, 145)),
        (4, 20, (222, 194, 145)),
        (18, 19, (222, 194, 145)),
        (10, 29, (222, 194, 145)),
        (28, 29, (222, 194, 145)),
        #Petit cailloux gris
        (22, 23, (140, 135, 125)),
        (9, 13, (140, 135, 125)),
    ]


class IceTile(RoadTile):

    color = (208, 241, 247) # Bleu ciel / glace "Wind" #D0F1F7
    facteur_max = 1.05
    grip = 0.5
    lim_drift = 0.02
    slide_friction = 0.0

    pixels = [(8, 20, (255, 255, 255)), # à la minecraft
              (10, 18, (255, 255, 255)), 
              (12, 16, (255, 255, 255)),
              (22, 10, (255, 255, 255)), 
              (24, 8, (255, 255, 255))
              ]

class LavaTile(RoadTile):
    """Remplace block de vide"""
    color = (228, 34, 23)
    kill = 1
    taille_pixel = 4
    pixels = [(12,12, (224, 128, 40)),
            (24, 24, (224, 128, 40)),
            (8, 20, (224, 128, 40)),
            (20, 8, (224, 128, 40)),
            (16, 0, (224, 128, 40)),
            (0, 16, (224, 128, 40)),
            (24, 0, (224, 128, 40)),
            (0, 24, (224, 128, 40)),
            (7,7,(200, 54, 8))]

class StartTile(RoadTile):
    color = (255, 255, 255) # Blanc, on va rajouter des carreaux noirs
    taille_pixel = 8
    pixels = [(0, 0, (0, 0, 0)),
            (16, 0, (0, 0, 0)),
            (8, 8, (0, 0, 0)),
            (24, 8, (0, 0, 0)),
            (0, 16, (0, 0, 0)),
            (16, 16, (0, 0, 0)),
            (8, 24, (0, 0, 0)),
            (24, 24, (0, 0, 0)),
    ]

class CPT(RoadTile): #Checkpoint Tile 
    
    def __init__(self, col: int, row: int, checkpoint_id: int):
        super().__init__(col, row) # Recupere les atributs de la classe roadtile
        self.checkpoint_id = checkpoint_id

    color = (255,182,193) # Rose clair 
    taille_pixel = 8
    pixels = [(0, 0, (255, 255, 50)), # Carreaux jaunes 
            (16, 0, (255, 255, 50)),
            (8, 8, (255, 255, 50)),
            (24, 8, (255, 255, 50)),
            (0, 16, (255, 255, 50)),
            (16, 16, (255, 255, 50)),
            (8, 24, (255, 255, 50)),
            (24, 24, (255, 255, 50)),
    ]
class BoostTile(RoadTile):

    color = (204,163,255) # Violet
    taille_pixel = 4
    pixels = [(12, 4, (255,255,255)),  # On dessine un + 
              (16, 4, (255,255,255)),
              (12, 8, (255,255,255)),  
              (16, 8, (255,255,255)),
              (12, 12, (255,255,255)), 
              (16, 12, (255,255,255)),
              (12, 16, (255,255,255)), 
              (16, 16, (255,255,255)),
              (12, 20, (255,255,255)), 
              (16, 20, (255,255,255)),
              (12, 24, (255,255,255)), 
              (16, 24, (255,255,255)),
              (4, 12, (255,255,255)),  
              (4, 16, (255,255,255)),
              (8, 12, (255,255,255)),  
              (8, 16, (255,255,255)),
              (20, 12, (255,255,255)), 
              (20, 16, (255,255,255)),
              (24, 12, (255,255,255)), 
              (24, 16, (255,255,255)),

              (3, 3, (191,139,255)),  # Violet + foncé dans les coins 
              (29, 29, (191,139,255)), 
    ]     

class ObjetTile(RoadTile):
 
    color = (57, 255, 20) # Vert electrique pour les blocs d'objet. Si on se chauffe on fait jaune puis point d'interrogation
    objet = True 

class CPT_base(RoadTile): # UNIQUEMENT pour facilement utiliser le constructeur
    color = (254,182,193) # Rose clair -1
# class BananaTile(RoadTile): à mediter sur comment implementer cet item 

#     color = (255, 255, 50) # Jaune façon faut que je reverifie
#     facteur_max = 0.3 # Slow