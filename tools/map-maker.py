import argparse
import os
import sys
from pathlib import Path
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"

import pygame

from constants import GRID_COLS, GRID_ROWS
from model.levels import TERRAINS



banniere = Path(__file__).with_name("banner.txt").read_text(encoding="utf-8")


def main():
    print(banniere.rstrip("\n"))
    # On fait passer notre arg apres le nom du module
    parser = argparse.ArgumentParser(description="Convertit un PNG en terrain.")
    parser.add_argument("image", help="Chemin du fichier PNG")
    args = parser.parse_args()
    img_path = Path(__file__).parent / "maps" / args.image

    try:
        image = pygame.image.load(str(img_path))
    except (OSError, pygame.error) as erreur:
        parser.error(str(erreur))

    taille = (GRID_COLS, GRID_ROWS)
    if image.get_size() != taille:
        largeur, hauteur = image.get_size()
        parser.error(f"Image de {largeur} × {hauteur} px, attendu {GRID_COLS} × {GRID_ROWS} px.")

    rgba = pygame.Surface(taille, pygame.SRCALPHA) # Image vide
    rgba.blit(image, (0, 0)) # Copie
    palette = {tile.color: lettre for lettre, tile in TERRAINS.items()}
    plan = []

    for y in range(GRID_ROWS):
        ligne = []
        for x in range(GRID_COLS):
            r, g, b, a = rgba.get_at((x, y))
            if a != 255:
                parser.error(f"Pixel transparent en ({x}, {y}).")
            if (r, g, b) not in palette:
                parser.error(f"Couleur inconnue en ({x}, {y}).")
            ligne.append(palette[(r, g, b)])
        plan.append("".join(ligne))

    print("NEW_CIRCUIT= [")
    for ligne in plan:
        print(f'    "{ligne}",')
    print("]")

    out = Path(img_path).with_suffix(".txt")

    with out.open("w", encoding="utf-8") as fichier:
        print("NEW_CIRCUIT = [", file=fichier)
        for ligne in plan:
            print(f'    "{ligne}",', file=fichier)
        print("]", file=fichier)

    print(f"Terrain enregistré dans {out}")


if __name__ == "__main__":
    main()

# ! USAGE : python -m tools.map-maker circuit.png   (IN MAIN)