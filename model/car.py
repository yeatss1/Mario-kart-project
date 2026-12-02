import pygame
import math as m
from constants import (
    CAR_ACCELERATION, CAR_BRAKE, CAR_REVERSE_ACCELERATION,
    CAR_MAX_SPEED, CAR_MAX_REVERSE_SPEED, CAR_OVERSPEED_DRAG,
    CAR_WIDTH, CAR_LENGTH, TILE_SIZE, CAR_TURN_ANGLE, CAR_FULL_TURN_SPEED,
    CAR_AIR_DRAG, CAR_STOP_SPEED,
    CAR_DRIFT_SLIDE, CAR_DRIFT_ALIGN, CAR_DRIFT_TURN_FACTOR,
    CAR_DRIFT_MIN_FRAMES, CAR_DRIFT_MAX_FRAMES,
    CAR_BOOST_FACTOR, CAR_BOOST_ACCELERATION,
)
 

class Car:
    """Voiture d'un joueur : position, vitesse, orientation, dérapage et boost."""

    def __init__(self, start_col: int, start_row: int, color, name: str):
        self.color = color
        self.name = name
        self.x = start_col * TILE_SIZE + TILE_SIZE // 2
        self.y = start_row * TILE_SIZE + TILE_SIZE // 2
        self.spawnX = self.x
        self.spawnY = self.y
        self.speed: float = 0.0
        # Orientation de la voiture (direction de l'avant), en radians, sens trigonométrique
        self.angle: float = 0.0
        # Direction réelle du déplacement, différente de angle quand la voiture dérape
        self.move_angle: float = 0.0
        self.car = self.build_car()
        self.facteur_max = 1  # Facteur de vitesse max du terrain sous la voiture
        self.grip = 1         # Adhérence du terrain sous la voiture
        self.tours = 0        # Compteur de tours
        self.checkpoints = 0  # Nombre de points de passage franchis dans le tour
        self.drift = False      # La voiture est-elle en train de déraper ?
        self.drift_frames = 0   # Nombre de frames depuis le début du dérapage
        self.boost_frames = 0   # Nombre de frames de boost restantes

    def accelerate(self) -> None:
        """Touche avancer : accélère en marche avant, ou freine en marche arrière."""
        if self.speed < 0:
            self.speed = min(0.0, self.speed + CAR_BRAKE)
        else:
            self.speed += CAR_ACCELERATION

    def decelerate(self) -> None:
        """Touche reculer : freine en marche avant, ou recule si la voiture est arrêtée."""
        if self.speed > 0:
            self.speed = max(0.0, self.speed - CAR_BRAKE)
        else:
            self.speed -= CAR_REVERSE_ACCELERATION

    def turn_amount(self) -> float:
        """Angle tourné en une frame : nul à l'arrêt, maximal au-delà de CAR_FULL_TURN_SPEED,
        négatif en marche arrière, et plus grand pendant un dérapage."""
        ratio = max(-1.0, min(self.speed / CAR_FULL_TURN_SPEED, 1.0))
        amount = CAR_TURN_ANGLE * ratio
        if self.drift:
            amount *= CAR_DRIFT_TURN_FACTOR
        return amount

    def turn_left(self) -> None:
        """Tourne à gauche (sens trigonométrique)."""
        self.angle += self.turn_amount()

    def turn_right(self) -> None:
        """Tourne à droite (sens horaire)."""
        self.angle -= self.turn_amount()

    def apply_air_drag(self) -> None:
        """Ralentit la voiture proportionnellement à sa vitesse (frottement de l'air)."""
        self.speed *= 1 - CAR_AIR_DRAG
        if abs(self.speed) < CAR_STOP_SPEED:
            self.speed = 0.0

    def start_boost(self, frames: int) -> None:
        """Lance un boost de `frames` frames, sans raccourcir un boost déjà en cours."""
        self.boost_frames = max(self.boost_frames, frames)

    def max_forward_speed(self) -> float:
        """Vitesse max en marche avant : dépend du terrain et d'un éventuel boost."""
        max_speed = CAR_MAX_SPEED * self.facteur_max
        if self.boost_frames > 0:
            max_speed *= CAR_BOOST_FACTOR
        return max_speed

    def clamp_speed(self) -> None:
        """Limite la vitesse. Au-dessus de la vitesse max (fin de boost, terrain plus lent),
        la voiture ralentit progressivement au lieu d'être freinée d'un coup."""
        max_forward = self.max_forward_speed()
        if self.speed > max_forward:
            self.speed = max(max_forward, self.speed * (1 - CAR_OVERSPEED_DRAG))
        self.speed = max(-CAR_MAX_REVERSE_SPEED, self.speed)

    def update_drift(self) -> None:
        """Rapproche la direction de déplacement de l'orientation de la voiture.
        La voiture dérape quand l'écart entre les deux dépasse CAR_DRIFT_SLIDE."""
        # Écart ramené entre -pi et pi (sinon 359° et 1° donneraient un écart de 358°)
        diff = (self.angle - self.move_angle + m.pi) % (2 * m.pi) - m.pi
        if abs(diff) > CAR_DRIFT_SLIDE and abs(self.speed) >= 0.1:
            self.drift = True
            self.drift_frames += 1
        elif self.drift:
            self.stop_drift()
        # Moins le terrain adhère, plus le déplacement met de temps à suivre l'orientation
        self.move_angle += diff * self.grip * CAR_DRIFT_ALIGN

    def stop_drift(self) -> None:
        """Termine le dérapage. Un dérapage assez long donne un boost proportionnel à sa durée."""
        self.drift = False
        if self.drift_frames >= CAR_DRIFT_MIN_FRAMES:
            self.start_boost(min(self.drift_frames, CAR_DRIFT_MAX_FRAMES))
        self.drift_frames = 0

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

    def build_car(self) -> pygame.Surface:
        """Dessine la voiture orientée vers la droite (angle 0)."""
        surf = pygame.Surface((CAR_LENGTH, CAR_WIDTH), pygame.SRCALPHA)
        pygame.draw.rect(surf, self.color, (0, 0, CAR_LENGTH, CAR_WIDTH),
                         border_radius=4)
        # Pare-brise, pour repérer l'avant de la voiture
        pygame.draw.rect(surf, (180, 220, 255),
                         (CAR_LENGTH - 18, 4, 8, CAR_WIDTH - 8), border_radius=2)
        return surf

    def get_rotated_car(self) -> tuple[pygame.Surface, pygame.Rect]:
        """Renvoie le sprite tourné selon l'orientation et son rectangle centré sur la voiture."""
        rotated = pygame.transform.rotate(self.car, m.degrees(self.angle))
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        return rotated, rect

    def respawn(self) -> None:
        """Remet la voiture à son point de départ, à l'arrêt, sans dérapage ni boost."""
        self.x, self.y = self.spawnX, self.spawnY
        self.speed = 0.0
        self.angle = 0.0
        self.move_angle = 0.0
        self.drift = False
        self.drift_frames = 0
        self.boost_frames = 0
