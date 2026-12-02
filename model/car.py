import pygame
import math as m
from constants import (
    CAR_ACCELERATION, CAR_BRAKE, CAR_REVERSE_ACCELERATION,
    CAR_MAX_SPEED, CAR_MAX_REVERSE_SPEED,
    CAR_WIDTH, CAR_LENGTH, TILE_SIZE, CAR_TURN_ANGLE,
    CAR_AIR_DRAG, CAR_STOP_SPEED,
    CAR_DRIFT_MAX_FPS, CAR_DRIFT_MIN_FPS, CAR_DRIFT_SLIDE
)

class Car:

    def __init__(self, start_col: int, start_row: int, color, name:str):
        self.color = color
        self.name = name
        self.x = start_col * TILE_SIZE + TILE_SIZE // 2
        self.y = start_row * TILE_SIZE + TILE_SIZE // 2
        self.spawnX = self.x
        self.spawnY = self.y
        self.speed: float = 0.0
        self.angle: float = 0.0
        self.car = self.build_car()
        self.facteur_max = 1 # Pour les modifications de vitesses selon les blocs
        self.grip = 1 # Adhérence de la voiture, sur glace on mettra 0.3 par exemple
        self.kill = 0 # Si égal à 1, la voiture "meurt", on fait respawn le joueur au point de depart
        self.tours = 0 # Compteur de tours
        self.checkpoints = 0 # Si besoin pour check les checkpoints
        #self.prev_tile = None # Tile precedente pour verifier qu'on n'augmente pas le nbr de tours ou CP de plus d'un à la fois
        
        self.move_angle = 0.0     # direction réelle du déplacement
        self.drift = False # drift ou non
        self.drift_FPS = 0 # frame de drift (60FPS)
        self.boost_FPS = 0 # frame de boost 

    def accelerate(self) -> None:
        """Touche avancer: accélère en marche avant / freine en marche arrière"""
        if self.speed < 0:
            self.speed = min(0.0, self.speed + CAR_BRAKE)
        else:
            self.speed += CAR_ACCELERATION

    def decelerate(self) -> None:
        """Touche reculer: freine en marche avant / recule si la voiture est arrêtée."""
        if self.speed > 0:
            self.speed = max(0.0, self.speed - CAR_BRAKE)
        else:
            self.speed -= CAR_REVERSE_ACCELERATION

    def turn_left(self):
        self.angle += CAR_TURN_ANGLE*self.grip 
        if self.drift : # pas le meme angle si on drift TEST
            self.angle += 1.4*CAR_TURN_ANGLE*self.grip
        
    def turn_right(self):
        self.angle -= CAR_TURN_ANGLE*self.grip
        if self.drift : # pas le meme angle si on drift
            self.angle -= 1.4*CAR_TURN_ANGLE*self.grip

    def apply_air_drag(self) -> None:
        """Ralentit la voiture proportionnellement à la vitesse"""
        self.speed *= 1-CAR_AIR_DRAG
        if abs(self.speed) < CAR_STOP_SPEED:
            self.speed = 0.

    def max_speed(self) -> None:
        """Limite la vitesse en marche avant/arrière"""
        if self.boost_FPS > 0:
            self.facteur_max += 0.75 # J'ai mis une addition au cas ou on est sur un bloc boost + drift
        self.speed = max(-CAR_MAX_REVERSE_SPEED, min(self.speed, CAR_MAX_SPEED))*self.facteur_max

    def update_position(self) -> None:
        """Frottements, Limite la vitesse puis déplace la voiture de "speed" pixels dans la direction de son angle"""

        if self.boost_FPS > 0:
            self.facteur_max = 1.1 # Petit boost de vitesse lors du drift, mais plus conséquent apres
            self.boost_FPS -= 1
        self.apply_air_drag()
        self.max_speed()    

        # diff entre l'arriere de la voiture et l'avant pour le drift : 
        diff = (self.angle - self.move_angle + m.pi) % (2 * m.pi) - m.pi #mdr merci vscode qui me propose ce poulet ?? (ça a l'air de très bien marcher)

        if abs(diff) > CAR_DRIFT_SLIDE and abs(self.speed) >= 0.1 : # DRIFT
            print(f"Le joueur {self.color} drift")
            self.drift = True
            self.drift_FPS += 1
        elif self.drift:
            self.stop_drift()


        self.move_angle += diff*self.grip*0.27
        self.x += self.speed * m.cos(self.move_angle)
        self.y -= self.speed * m.sin(self.move_angle)    #Axe y orienté vers le bas

        # print(round(self.speed, 2)) ça faisait lag le code à la mort

    def build_car(self) -> pygame.Surface:
        """Dessine la voiture orientée vers la droite (angle 0)"""
        surf = pygame.Surface((CAR_LENGTH, CAR_WIDTH), pygame.SRCALPHA)
        pygame.draw.rect(surf, self.color, (0, 0, CAR_LENGTH, CAR_WIDTH),
                         border_radius=4)

        #Dessin d'un pare prise pour repérer l'avant
        pygame.draw.rect(surf, (180, 220, 255), (CAR_LENGTH-18, 4, 8, CAR_WIDTH-8), border_radius=2)
        return surf

    def get_rotated_car(self) -> tuple[pygame.Surface, pygame.Rect]:
        """Renvoie le car tourné selon l'angle et on rectangle centré sur la voiture"""
        rotated = pygame.transform.rotate(self.car, m.degrees(self.angle))
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        return rotated, rect

    def respawn(self) -> None:
        # On va s'en servir quand la voiture va sortir de la fenetre de jeu
        self.x, self.y = self.spawnX, self.spawnY
        self.speed = 0.0
        self.angle = 0.0
        self.drift_FPS, self.boost_FPS = 0, 0       

    def stop_drift(self):
        self.drift = False
        if self.drift_FPS >= CAR_DRIFT_MIN_FPS: # Pour rajouter un boost de vitesse à la fin du drift
            self.boost_FPS = min(self.drift_FPS, CAR_DRIFT_MAX_FPS)
            self.facteur_max = 1.2 # test
        self.drift_FPS = 0