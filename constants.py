WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
FPS = 60

TILE_SIZE = 32 # 2 fois plus de tiles qu'au départ pour avoir des circuits plus précis
GRID_COLS = 32
GRID_ROWS = 24

CAR_ACCELERATION = 0.2
CAR_BRAKE = 0.1
CAR_REVERSE_ACCELERATION = 0.1

CAR_AIR_DRAG = 0.017     #Frottement de l'air - fraction de vitesse perdue par frame
CAR_STOP_SPEED = 0.03   #En dessous de cette vitesse -> Voiture arrétée
CAR_MAX_SPEED = 7
CAR_MAX_REVERSE_SPEED = 3
CAR_OVERSPEED_DRAG = 0.03 # Ralentissement par frame quand la voiture dépasse sa vitesse max (boost)

CAR_WIDTH = 25
CAR_LENGTH = 40

CAR_TURN_ANGLE = 0.04
CAR_FULL_TURN_SPEED = 2.0 # Vitesse à partir de laquelle la voiture tourne au maximum


# DRIFT 
CAR_DRIFT_TURN_FACTOR = 1.4     #dérapage facilite le virage
CAR_DRIFT_REALIGN = 0.08        #Part rattrapée par frame (ecart des 2 angles) 
CAR_DRIFT_END = 0.1            #rad à partir duquel la voiture readhère


# Boost
CAR_BOOST_FACTOR = 1.5          # Multiplie la vitesse max pendant un boost
CAR_BOOST_ACCELERATION = 0.3    # Accélération supplémentaire par frame
CAR_BOOST_TILE_FRAMES = 45      # Durée du boost


class GameState:
    MENU = "menu"
    MENU_JEU = "menu_jeu"
    RACING = "racing"
    WIN = "win"
    NAME_CHOICE = "name_choice"


# --- Couleurs UI ---
COLOR_BG = (15, 15, 25)
COLOR_TEXT = (240, 240, 240)
COLOR_ACCENT = (255, 200, 0)
COLOR_PANEL = (30, 30, 50)
COLOR_PANEL_BORDER = (60, 60, 100)



NOMS_CIRCUITS = ["NASCAR", "RAGE", "RALLY"]