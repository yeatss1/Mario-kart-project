from constants import GameState, GRID_ROWS, GRID_COLS
from model import car
from model.car import Car # drop_objet
from model.circuit import Circuit
from model.road_tile import RoadTile, StartTile, CPT, ObjetTile, BoostTile
from model.levels import ringTerrain, construire_circuit, CIRCUITS
from constants import CAR_BOOST_TILE_FRAMES, NOMS_CIRCUITS
import random

class GameModel:

    def __init__(self):
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.cars : list[Car] | None = None # 2 voitures
        self.winner : Car | None = None # Gagnant de la course
        self.player_names = ["", ""]
        self.active_name_index = 0 # Permet de gerer la selection de nom
        self.cp = True

        self.selected = 0 

    def select_next(self) -> None:
        self.selected = (self.selected + 1) % 3

    def select_previous(self) -> None:
        self.selected = (self.selected - 1) % 3

    def load_circuit(self) -> None:
        circuit = CIRCUITS[self.selected]
        if NOMS_CIRCUITS[self.selected] == "NASCAR":
            self.cp = True
        else:
            self.cp = False
        self.circuit = construire_circuit(circuit["plan"], circuit["departs"])
        colors = [(255, 0, 0), (0, 120, 255)]
        self.cars = [
            Car(col, row, color, name)
            for (col, row), color, name in zip(
                self.circuit.depart, colors, self.player_names
            )
        ]

    # def load_circuit_construct(self) -> None:
    #     self.circuit = construire_circuit(CIRCUITS[self.selected])
    #     self.cars = [Car(col, row, color)
    #         for (col, row), color in zip(self.circuit.starts, [(255, 0, 0), (0, 120, 255)])]
    #     self.spawn_car()

    # Fonction depart de la course (ici (7,1) signifie que la voiture va apparaitre en
    # colonne 7 ligne 1 du circuit
    def spawn_car(self) -> None:
        self.car = Car(7, 1, (255,0,0))

    def update(self) -> None:
        """met à jour chaque voiture: effet de case, terrain, déplacement"""
        if self.state != GameState.RACING or self.circuit is None:
            return


        for car in self.cars:
            tile = self.circuit.get_tile_at_pixel(car.x, car.y)
            
            if tile is not car.tile:
                self.on_enter(car, tile, car.tile)
                car.tile = tile


            if tile is None or tile.kill == 1:
                if not self.cp:
                    car.checkpoints.clear()
                car.respawn()
                car.tile = None
                continue
            
            car.set_terrain(tile)
            car.update_position()
            
            # if car.objet != None :
            #     if 


    def on_enter(self, car, new_tile, tile): 
        if isinstance(new_tile, CPT):
            car.checkpoints.add(new_tile.checkpoint_id)
            if self.cp:
                car.save_respawn()

        if isinstance(new_tile, StartTile) and not isinstance(tile, StartTile) and len(car.checkpoints) == 3:
            car.tours += 1
            car.checkpoints.clear()
            if self.cp :
                car.save_respawn()

            if car.tours >= self.circuit.tours:
                self.winner = car
                self.state = GameState.WIN

        if isinstance(new_tile, BoostTile):
            car.start_boost(CAR_BOOST_TILE_FRAMES)
        
        return # On finit direct

        # if isinstance(new_tile, ObjetTile) and not isinstance(tile, ObjetTile) and car.objet is None:
        #     car.objet = drop_objet()






# PARTIE OBJETS / JE VAIS REVENIR DESSUS PLUS TARD JAI DU MAL ET FAUT FAIRE DERAPAGE FIRST

# Dico des différents objets selon leurs rareté /////// A VOIR SI ON METS CE DICO DANS CONSTANTS.PY
LISTES_OBJETS = {"Commun":["Boost", "Banane"],
                    "Rare": ["Bombe"],
                    "Epique": ["Etoile"], 
                    "Legendaire": ["Carapace bleue"],}
# Proba de drop des objets selon leur rareté en % 
PROBAS_RARETE = {"Commun": 60, "Rare": 20, "Epique": 15, "Legendaire": 5} 

def drop_objet(self):
    rarete = random.choices(list(PROBAS_RARETE),list(PROBAS_RARETE.values()))[0] # Recupere une rarete selon son poids   
    nom = random.choice(self.LISTES_OBJETS[rarete]) # Recupere un objet random dans cette rarete

    return nom 

# def use_object(self, car):
#     if car.objet is None:
#         return
#     if car.objet == "Boost":
#         car.facteur_max = 1.5    
#     if car.objet == "Banane" : 
#         pos = (self.x, self.y) 
#         tile = self.circuit.get_tile_at_pixel(car.x, car.y)
#         # self.circuit.
#     # if car.objet == "Etoile" : 
#     #     car.invulnerable = True
#     # if car.objet == "Carapace bleue" : 

#     # if car.objet == "Bombe" : 

#     car.objet = None
