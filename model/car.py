import pygame
import math as m
from constants import (
    CAR_ACCELERATION, CAR_BRAKE, CAR_REVERSE_ACCELERATION,
    CAR_MAX_SPEED, CAR_MAX_REVERSE_SPEED, CAR_OVERSPEED_DRAG,
    CAR_WIDTH, CAR_LENGTH, TILE_SIZE, CAR_TURN_ANGLE, CAR_FULL_TURN_SPEED,
    CAR_AIR_DRAG, CAR_STOP_SPEED,
    CAR_DRIFT_REALIGN, CAR_DRIFT_END,
    CAR_BOOST_FACTOR, CAR_BOOST_ACCELERATION, CAR_DRIFT_TURN_FACTOR
)
 

class Car:
    """Voiture d'un joueur: position, vitesse, orientation et dérapage"""

    def __init__(self, start_col: int, start_row: int, color, name: str):
        self.color = color
        self.name = name
        self.x = start_col * TILE_SIZE + TILE_SIZE // 2
        self.y = start_row * TILE_SIZE + TILE_SIZE // 2

        self.spawnX = self.x
        self.spawnY = self.y
        self.respawnX, self.respawnY = self.x, self.y
        self.respawn_angle = 0.0

        self.tile = None
        self.speed: float = 0.0

        self.angle: float = 0.0         #Orientation de la voiture (radians, sens trigo)
        self.move_angle: float = 0.0    #Direction réelle du déplacement
        self.drift = False

        self.boost_frames = 0   #Nb frames de boost restantes
        self.tours = 0          #Compteur de tours
        self.checkpoints: set[int] = set()  # Set conservant chaque valeur de checkpoint (1 seul possible par tour)

        #Propriétés du terrain sur la voiture (maj dans set_terrain)
        self.facteur_max = 1    #Facteur de vitesse max du terrain sous la voiture
        self.grip = 1           #Adhérence du terrain sous la voiture
        self.lim_drift = 1      #Charge latérale à partir de laquelle la voiture derape
        self.slide_friction = 0

        self.car = self.build_car()

        # Setup du drif
        self.car_drift = self.car.copy()
        marge = 8
        self.car_drift = pygame.Surface(
            (CAR_LENGTH + 2 * marge, CAR_WIDTH), pygame.SRCALPHA
        )

        for y, sens in [(6, -1), (CAR_WIDTH - 7, 1)]:
            # Flamme bleue
            pygame.draw.polygon(self.car_drift, (50, 150, 255), [
                (marge + 4, y - 3),
                (0, y + sens * 4),
                (marge + 4, y + 3),
            ])

            # Coeur clair
            pygame.draw.polygon(self.car_drift, (195, 245, 255), [
                (marge + 4, y - 2),
                (marge - 3, y + sens * 2),
                (marge + 4, y + 2),
            ])

        self.car_drift.blit(self.car, (marge, 0))


    def set_terrain(self, tile) -> None:
        """Récupère les proprietes du terrain sous la voiture"""
        self.facteur_max = tile.facteur_max
        self.grip = tile.grip
        self.lim_drift = tile.lim_drift
        self.slide_friction = tile.slide_friction




    def accelerate(self) -> None:
        """Touche avancer: accélère en marche avant/ freine en marche arrière
            La traction influe"""
        if self.speed < 0:
            self.speed = min(0.0, self.speed+CAR_BRAKE * self.grip)
        else:
            self.speed += CAR_ACCELERATION * self.grip

    def decelerate(self) -> None:
        """Touche reculer: freine en marche avant, ou recule si la voiture est arrêtée
            La traction influe"""
        if self.speed > 0:
            self.speed = max(0.0, self.speed-CAR_BRAKE * self.grip)
        else:
            self.speed -= CAR_REVERSE_ACCELERATION * self.grip




    def turn_amount(self) -> float:
        """Angle tourné en une frame: 
            - Nul à l'arret
            - Max pour speed > CAR_FULL_TURN_SPEED
            - Augmenté en dérapage
            - Négatif en marche arrière
        """
        ratio = self.speed / CAR_FULL_TURN_SPEED
        amount = CAR_TURN_ANGLE * max(-1, min(ratio, 1))   #Bornage
        if self.drift:
            amount *= CAR_DRIFT_TURN_FACTOR
        return amount

    def turn_left(self) -> None:
        """Tourne à gauche"""
        self.angle += self.turn_amount()

    def turn_right(self) -> None:
        """Tourne à droite"""
        self.angle -= self.turn_amount()




    def apply_air_drag(self) -> None:
        """Ralentit la voiture proportionnellement à la vitesse"""
        self.speed *= 1 - CAR_AIR_DRAG
        if abs(self.speed) < CAR_STOP_SPEED:
            self.speed = 0.0

    def start_boost(self, frames: int) -> None:
        """Lance un boost de `frames` frames, sans raccourcir un boost déjà en cours."""
        self.boost_frames = max(self.boost_frames, frames)

    def max_forward_speed(self) -> float:
        """Vitesse max en marche avant: dépend du terrain et d'un éventuel boost."""
        max_speed = CAR_MAX_SPEED * self.facteur_max
        if self.boost_frames > 0:
            max_speed *= CAR_BOOST_FACTOR
        return max_speed

    def clamp_speed(self) -> None:
        """baisse progressivement la vitesse (apres boost/ changement terrain)"""
        max_forward = self.max_forward_speed()
        if self.speed > max_forward:
            self.speed = max(max_forward, self.speed * (1 - CAR_OVERSPEED_DRAG))
        self.speed = max(-CAR_MAX_REVERSE_SPEED, self.speed)




    def angle_gap(self) -> float:
        """écart entre l'orientation et la direction de deplacement (ramené entre -pi et pi)"""
        gap = self.angle - self.move_angle
        while gap > m.pi:
            gap -= 2*m.pi
        while gap < -m.pi:
            gap += 2*m.pi
        return gap

    def update_drift(self) -> None:
        """Décide si la voiture adhère ou dérape, puis met à jour sa direction de déplacement"""
        gap = self.angle_gap()

        if not self.drift:
            lateral = abs(gap * self.speed)
            if lateral > self.lim_drift:
                self.drift = True
            else:
                self.move_angle = self.angle

        if self.drift:
            self.move_angle += gap*CAR_DRIFT_REALIGN   #RÉALIGNEMENT PROGRESSIF
            self.speed *= 1-self.slide_friction     #friction du terrain
            if abs(self.angle_gap()) < CAR_DRIFT_END:
                self.drift = False




    def update_position(self) -> None:
        """Applique boost, frottements, vitesse max et dérapage, puis déplace la voiture."""
        if self.boost_frames > 0:
            self.speed += CAR_BOOST_ACCELERATION
            self.boost_frames -= 1
        self.apply_air_drag()
        self.clamp_speed()
        self.update_drift()
        self.x += self.speed * m.cos(self.move_angle)
        self.y -= self.speed * m.sin(self.move_angle)  # Axe y orienté vers le bas

    def get_rotated_car(self) -> tuple[pygame.Surface, pygame.Rect]:
            """Renvoie le sprite tourné selon l'orientation et son rectangle centré sur la voiture."""
            sprite = self.car_drift if self.drift else self.car
            rotated = pygame.transform.rotate(sprite, m.degrees(self.angle))
            rect = rotated.get_rect(center=(int(self.x), int(self.y)))
            return rotated, rect


    

    def build_car(self) -> pygame.Surface:
        """Dessine la voiture orientée vers la droite (angle 0)."""
        surf = pygame.Surface((CAR_LENGTH, CAR_WIDTH), pygame.SRCALPHA)
        sombre = (self.color[0] // 2, self.color[1] // 2, self.color[2] // 2)

        #Carrosserie et contours
        body = pygame.Rect(2, 3, CAR_LENGTH-4, CAR_WIDTH-6)
        pygame.draw.rect(surf, self.color, body, border_radius=7)
        pygame.draw.rect(surf, sombre, body, width=1, border_radius=7)
        
        #Bande de course
        pygame.draw.rect(surf, (240, 240, 240), (4, CAR_WIDTH // 2 - 2, CAR_LENGTH - 8, 4))

        #Phares
        pygame.draw.rect(surf, (255, 230, 120), (CAR_LENGTH - 5, 5, 3, 4), border_radius=1)
        pygame.draw.rect(surf, (255, 230, 120), (CAR_LENGTH - 5, CAR_WIDTH - 9, 3, 4), border_radius=1)

        #Pares-brises
        pygame.draw.rect(surf, (170, 215, 255), (CAR_LENGTH - 17, 6, 6, CAR_WIDTH - 12), border_radius=2)
        pygame.draw.rect(surf, (90, 130, 170), (9, 7, 4, CAR_WIDTH - 14), border_radius=1)

        return surf


    def save_respawn(self) -> None:
        """Memorise position de respawn"""
        self.respawnX, self.respawnY = self.x, self.y
        self.respawn_angle = self.angle

    def respawn(self) -> None:
        """Remet la voiture au dernier checkpoint si la map est "NASCAR", point de départ sinon, à l'arrêt, sans dérapage ni boost."""
        self.x, self.y = self.respawnX, self.respawnY
        self.angle = self.respawn_angle
        self.move_angle = self.respawn_angle

        self.speed = 0.0
        self.drift = False
        self.boost_frames = 0
