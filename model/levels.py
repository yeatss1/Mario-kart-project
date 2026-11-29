from model.circuit import Circuit
from model.road_tile import GrassTile, RoadTile

ringTerrain = [
    "HHHHHHHHHHHHHHHH",
    "HHHHHHRRRRHHHHHH",
    "HHHHRRRRRRRRHHHH",
    "HHHHRRHHHHRRHHHH",
    "HHHRRHHHHHHRRHHH",
    "HHHRRHHHHHHRRHHH",
    "HHHRRHHHHHHRRHHH",
    "HHHRRHHHHHHRRHHH",
    "HHHHRRHHHHRRHHHH",
    "HHHHRRRRRRRRHHHH",
    "HHHHHHRRRRHHHHHH",
    "HHHHHHHHHHHHHHHH",
]

terrains = {
    "R": RoadTile,
    "H": GrassTile,
}

def construire_circuit(circuit: list[str]) -> Circuit:
    grille = []

    for row, ligne in enumerate(circuit):
        rangee = []

        for col, lettre in enumerate(ligne):
            if lettre not in terrains:
                raise ValueError(f"Terrain inconnu {lettre!r} en ({col}, {row})")

            classe_case = terrains[lettre]
            case = classe_case(col, row)
            rangee.append(case)

        grille.append(rangee)

    return Circuit(grille)