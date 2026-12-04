from constants import GameState, GRID_ROWS, GRID_COLS
from model import car
from model.car import Car # drop_objet
from model.circuit import Circuit
from model.road_tile import RoadTile, StartTile, CPT, ObjetTile, BoostTile
from model.levels import ringTerrain, construire_circuit, CIRCUITS
from constants import CAR_BOOST_TILE_FRAMES
import random

class GameModel:

    def __init__(self):
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.cars : list[Car] | None = None # 2 voitures
        self.winner : Car | None = None # Gagnant de la course
        self.player_names = ["", ""]
        self.active_name_index = 0 # Permet de gerer la selection de nom

        self.selected = 0 
        self.countdown = 0 #compte à rebours avant le départ de la course (s)

    def select_next(self) -> None:
        self.selected = (self.selected + 1) % 3

    def select_previous(self) -> None:
        self.selected = (self.selected - 1) % 3

    def load_circuit(self) -> None:
        circuit = CIRCUITS[self.selected]
        self.circuit = construire_circuit(circuit["plan"], circuit["departs"])
        colors = [(255, 0, 0), (0, 120, 255)]
        self.cars = [
            Car(col, row, color, name)
            for (col, row), color, name in zip(
                self.circuit.depart, colors, self.player_names
            )
        ]
        self.countdown = 3 # 3s avant le départ de la course 

    # Fonction depart de la course (ici (7,1) signifie que la voiture va apparaitre à
    # la colonne 7 ligne 1 du circuit
    def spawn_car(self) -> None:
        self.car = Car(7, 1, (255,0,0))

    def update(self) -> None:
        """met à jour chaque voiture: effet de case, terrain, déplacement"""
        
        if self.countdown > 0: # la course n'a pas encore commencé; on ne lance pas les updates
            return
    
        if self.state != GameState.RACING or self.circuit is None:
            return
        
        for car in self.cars:
            tile = self.circuit.get_tile_at_pixel(car.x, car.y)
            
            if tile is not car.tile:
                self.on_enter(car, tile, car.tile)
                car.tile = tile

            if tile is None or tile.kill == 1:
                car.respawn()
                car.tile = None
                continue
            
            car.set_terrain(tile)
            car.update_position()
        

    def on_enter(self, car, new_tile, tile): 
        if isinstance(new_tile, CPT):
            car.checkpoints.add(new_tile.checkpoint_id)

        if isinstance(new_tile, StartTile) and not isinstance(tile, StartTile) and len(car.checkpoints) == 3:
            car.tours += 1
            car.checkpoints.clear()

            if car.tours >= self.circuit.tours:
                self.winner = car
                self.state = GameState.WIN
    
        if isinstance(new_tile, BoostTile):
            car.start_boost(CAR_BOOST_TILE_FRAMES)
        
        return # On finit direct

# PARTIE OBJETS /  ABANDONNE PAR MANQUE DE TEMPS 

# Dico des différents objets selon leurs rareté /////// A VOIR SI ON METS CE DICO DANS CONSTANTS.PY
# LISTES_OBJETS = {"Commun":["Boost", "Banane"],
#                     "Rare": ["Bombe"],
#                     "Epique": ["Etoile"], 
#                     "Legendaire": ["Carapace bleue"],}
# # Proba de drop des objets selon leur rareté en % 
# PROBAS_RARETE = {"Commun": 60, "Rare": 20, "Epique": 15, "Legendaire": 5} 

# def drop_objet(self):
#     rarete = random.choices(list(PROBAS_RARETE),list(PROBAS_RARETE.values()))[0] # Recupere une rarete selon son poids   
#     nom = random.choice(self.LISTES_OBJETS[rarete]) # Recupere un objet random dans cette rarete

#     return nom 
