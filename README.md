# Mario-kart-project

Jeu de course de voitures 2D pour deux joueurs sur un même clavier, inspiré de Mario Kart et de Trackmania.
Projet réalisé dans le cadre du cours de Python du M1 Robotique de Sorbonne Université.

## Prérequis

- **Python 3.10 à 3.13** (pygame ne supporte pas encore officiellement Python 3.14)
- **Git**

## Installation

git clone https://github.com/yeatss1/Mario-kart-project.git
cd Mario-kart-project
python -m pip install pygame


Optionnel: utiliser un environnement virtuel avant l'installation des dépendances.

python -m venv .venv
#### Windows
.venv\Scripts\activate
#### macOS / Linux
source .venv/bin/activate


## Lancement

Depuis la racine du projet (le dossier qui contient `main.py`):

python main.py


## Commandes

| Action | Touches |
|---|---|
| Lancer une course (menu) | Entrée |
| Quitter (menu) | Échap |
| Accélérer | Z ou ↑ |
| Freiner / reculer | S ou ↓ |
| Tourner à gauche | Q ou ← |
| Tourner à droite | D ou → |

## Regles du jeu 

3 tours, passer les 3 points de passage avant la ligne d'arrivée

## Choix de gameplay

Uniquement la map "NASCAR" permet de respawn au checkpoint, les autres respawn au point de départ (plus fun), la lave remplace le vide (mêmes fonctionnalités)

## Structure du projet

Le code suit l'architecture MVC (Modèle / Vue / Contrôleur).

```
main.py                     Point d'entrée: initialise pygame et lance le contrôleur
constants.py                Constantes globales (fenêtre, grille, voiture, couleurs, états du jeu)
model/
    game_model.py           État global du jeu (menu, course), circuit et voiture
    car.py                  Voiture: position, vitesse, angle, sprite
    circuit.py              Circuit: grille de cases et accès par case ou par pixel
    road_tile.py            Case de route
    levels.py               Constructeur de terrain
view/
    game_view.py            Affichage du menu et de la course avec pygame
controller/
    game_controller.py      Boucle de jeu, gestion des événements et des états
    input_handler.py        Correspondance entre touches du clavier et actions
tools/
    map-maker.py            Utilitaire de construction graphique pour les terrains
```

### Exemple de conception : Choix du pseudo

Pour illustrer comment nous avons implémenté les fonctionnalités les plus lourdes, voici un graphique type de conception. Ces graphiques permettent de décrire les fonctions ajoutées tout en gardant une trace des fichiers modifiés.

Le schéma ci-dessous présente les fichiers et les fonctions qui interviennent à chaque étape. Une étoile (`*`) correspond à une nouvelle méthode, à une nouvelle fonction ou à un nouvel attribut.

![Schéma de conception du choix du pseudo](docs/choix-du-pseudo.jpeg)

### Utilisation de l'utilitaire de terrain
Pour construire plus facilement des terrains, nous avons créé un utilitaire qui permet de convertir une image « pixel art » au format 32 × 24 (soit le format du terrain) en une chaîne de lettres utilisable. Même s’il est très utile, il présente pour l’instant deux problèmes principaux :

- Il ne prend en compte que les couleurs exactes des cases.
- Il ne permet pas de créer les checkpoints dans l’ordre.

Utilisation : `python -m tools.map-maker circuit.png`   (IN MAIN)
Placement des images : tools/maps

## Utilisation des outils d'IA

- Explication globale de prélecture pour la prise en main du code
- Plan d'amélioration/correction
- Code "corrigé" de `car.py` (commit : `1a6fe2a`)
- Élaboration de la mécanique du drift (code développé à la main) + débogage (remplace les modifs LLM du commit `1a6fe2a`)
- Design du bloc `RallyTile`
- Débogage/amélioration de blocs de code dans l'intégralité du projet
- Aide au développement de l'outil de lecture de pixel art
- Conception d'interface & effet visuel de dérapage