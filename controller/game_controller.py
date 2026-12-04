import pygame
import sys
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, FPS,
    GameState
)
from model.game_model import GameModel
from view.game_view import GameView
from controller.input_handler import InputHandler, P1_INPUTS, P2_INPUTS
COUNTDOWN = pygame.USEREVENT + 1 

class GameController:

    def __init__(self):
        """initialisation du jeu en ouvrant la fenetre, le temps, le model ect"""
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.model = GameModel()
        self.view = GameView(self.screen)
        self.input_handlers = [InputHandler(P1_INPUTS), InputHandler(P2_INPUTS)]
        self.running = True

    def run(self) -> None:
        """Execute chaque frames en gérant chaques evennements clavier"""
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(FPS)

    def handle_events(self) -> None:
        """Determine la catégorie de l'évennement clavier:
            - Quitter
            - Choix des noms
            - Touche autre (en jeu, menus)
            """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit()
            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event.key)
            elif event.type == pygame.TEXTINPUT and self.model.state == GameState.NAME_CHOICE:
                i = self.model.active_name_index
                self.model.player_names[i] += event.text
            elif event.type == COUNTDOWN:
                self.model.countdown -= 1
                if self.model.countdown < 0:                 # "GO !" has been shown for 1 s
                    pygame.time.set_timer(COUNTDOWN, 0)    

    def handle_keydown(self, key: int) -> None:
        """Gère le GameState:
            - MENU = Menu principal
            - NAME_CHOICE = Choix pseudos
            - MENU_JEU = Choix circuit
            - RACING = En jeu
            - WIN = Fin du jeu
        """
        state = self.model.state

        if state == GameState.MENU:
            self.handle_menu_key(key)
        elif state == GameState.MENU_JEU:
            self.handle_menu_jeu_key(key)
        elif state == GameState.RACING:
            if key == pygame.K_ESCAPE:
                pygame.time.set_timer(COUNTDOWN, 0) # stop le countdown si on quitte la course avant le début
                self.model.state = GameState.MENU_JEU  
        elif state == GameState.WIN:
            if key == pygame.K_RETURN:
                self.model.state = GameState.MENU_JEU
        elif state == GameState.NAME_CHOICE:
            self.handle_name_key(key)

    def handle_menu_key(self, key: int) -> None:
        # Premier menu / ecran principal façon
        if key == pygame.K_RETURN:
            self.model.state = GameState.NAME_CHOICE
        elif key == pygame.K_ESCAPE: #Quitte le jeu
            self.quit()

    def handle_menu_jeu_key(self, key:int):
        if key in (pygame.K_RIGHT, pygame.K_d): # d ou fleche de droite -> choix terrain
            self.model.select_next()
        elif key in (pygame.K_LEFT, pygame.K_q): # q ou fleche de gauche
            self.model.select_previous()
        elif key == pygame.K_RETURN: # entrée
            self.model.load_circuit() #charge le circuit
            self.model.state = GameState.RACING # change l'état en mode "racing"
            pygame.time.set_timer(COUNTDOWN, 1000) #demarre le compte à rebours (1s)
        elif key == pygame.K_ESCAPE:
            self.model.state = GameState.MENU # retour au menu d'accueil


    def handle_name_key(self, key: int) -> None:
        names = self.model.player_names
        i = self.model.active_name_index
        if key == pygame.K_RETURN:
            for j, name in enumerate(names):
                names[j] = name.strip() or f"Joueur {j + 1}" # Si vide, nom par default
            self.model.state = GameState.MENU_JEU
        elif key == pygame.K_BACKSPACE:
             names[i] = names[i][:-1] # Retrait du dernier char
        elif key == pygame.K_TAB:
            self.model.active_name_index = (i + 1) % len(names) # 1 ou 0
        elif key == pygame.K_ESCAPE:
            self.model.state = GameState.MENU

    def update(self) -> None:
        """Lance l'application des actions des touches"""
        if self.model.state != GameState.RACING:
            return

        if self.model.countdown <= 0: # On update seulement quand la course à commencé, soit quand le countdown est INFERIEUR à 0 
            #(important car j'avais mis égal à 0 de base mais ça marchait plus vu que le countdown continue à decrementer.
            for car, handler in zip(self.model.cars, self.input_handlers):
                self.apply_input(car, handler.get_inputs())
            self.model.update()


    def apply_input(self, car, player_input) -> None:
        """Applique les actions des touche en jeu"""
        # IN GAME INPUTS ////////////////////////////////////////////////
        if player_input['accelerate']:
            car.accelerate()
        if player_input['decelerate']:
            car.decelerate()
        if player_input['turn_left']:
            car.turn_left()
        if player_input['turn_right']:
            car.turn_right()

    def render(self) -> None:
        self.view.draw(self.model)

    def quit(self) -> None:
        self.running = False
        pygame.quit()
        sys.exit()
