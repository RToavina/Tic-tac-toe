"""Jeu de morpion jouable dans la console."""

import random


LIGNES_GAGNANTES = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
)


def afficher_plateau(plateau: list[str]) -> None:
    """Affiche le plateau avec les numéros des cases encore libres."""
    cases = [case if case != " " else str(index + 1) for index, case in enumerate(plateau)]
    print()
    print(f" {cases[0]} | {cases[1]} | {cases[2]}")
    print("---+---+---")
    print(f" {cases[3]} | {cases[4]} | {cases[5]}")
    print("---+---+---")
    print(f" {cases[6]} | {cases[7]} | {cases[8]}")
    print()


def a_gagne(plateau: list[str], symbole: str) -> bool:
    """Retourne True si le symbole occupe une ligne gagnante."""
    return any(all(plateau[index] == symbole for index in ligne) for ligne in LIGNES_GAGNANTES)


def plateau_plein(plateau: list[str]) -> bool:
    """Retourne True si toutes les cases sont occupées."""
    return " " not in plateau


def demander_case(plateau: list[str], joueur: str) -> int | None:
    """Demande une case valide; None permet de quitter la partie."""
    while True:
        choix = input(f"Joueur {joueur}, choisissez une case (1-9, q pour quitter) : ").strip().lower()

        if choix == "q":
            return None

        if not choix.isdigit() or not 1 <= int(choix) <= 9:
            print("Entrez un numéro entre 1 et 9.")
            continue

        index = int(choix) - 1
        if plateau[index] != " ":
            print("Cette case est déjà occupée.")
            continue

        return index


def choisir_mode() -> str | None:
    """Demande si la partie se joue à deux ou contre l'ordinateur."""
    while True:
        choix = input("Choisissez un mode : 1. Joueur contre joueur | 2. Contre l'ordinateur | q. Quitter : ").strip().lower()

        if choix == "q":
            return None
        if choix == "1":
            return "pvp"
        if choix == "2":
            return "ordi"

        print("Choisissez 1, 2 ou q.")


def choisir_case_ordinateur(plateau: list[str]) -> int:
    """Choisit une case selon une stratégie simple."""
    cases_libres = [index for index, case in enumerate(plateau) if case == " "]

    for symbole in ("O", "X"):
        for index in cases_libres:
            plateau[index] = symbole
            victoire_possible = a_gagne(plateau, symbole)
            plateau[index] = " "
            if victoire_possible:
                return index

    if plateau[4] == " ":
        return 4

    coins_libres = [index for index in (0, 2, 6, 8) if plateau[index] == " "]
    if coins_libres:
        return random.choice(coins_libres)

    return random.choice(cases_libres)


def jouer() -> None:
    """Lance une partie complète de morpion."""
    mode = choisir_mode()
    if mode is None:
        print("Partie terminée.")
        return

    plateau = [" "] * 9
    joueur = "X"

    print("=== MORPION ===")
    print("Les cases sont numérotées de 1 à 9.")
    afficher_plateau(plateau)

    while True:
        if mode == "ordi" and joueur == "O":
            print("L'ordinateur réfléchit...")
            index = choisir_case_ordinateur(plateau)
        else:
            index = demander_case(plateau, joueur)

        if index is None:
            print("Partie terminée.")
            return

        plateau[index] = joueur
        afficher_plateau(plateau)

        if a_gagne(plateau, joueur):
            print(f"Le joueur {joueur} a gagné !")
            return

        if plateau_plein(plateau):
            print("Match nul !")
            return

        joueur = "O" if joueur == "X" else "X"


if __name__ == "__main__":
    jouer()