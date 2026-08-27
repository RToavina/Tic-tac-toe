"""Jeu de morpion jouable avec une interface graphique ou dans la console."""

import random
import tkinter as tk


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


def jouer_console() -> None:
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


class InterfaceMorpion:
    """Interface Tkinter permettant de jouer au morpion avec la souris."""

    COULEUR_FOND = "#f5f1e8"
    COULEUR_CASE = "#fffdf8"
    COULEUR_TEXTE = "#25323b"
    COULEUR_X = "#d95d39"
    COULEUR_O = "#287f83"

    def __init__(self, fenetre: tk.Tk) -> None:
        self.fenetre = fenetre
        self.fenetre.title("Morpion")
        self.fenetre.configure(bg=self.COULEUR_FOND)
        self.fenetre.resizable(False, False)

        self.mode = tk.StringVar(value="ordi")
        self.message = tk.StringVar()
        self.plateau = [" "] * 9
        self.joueur = "X"
        self.partie_terminee = False
        self.boutons: list[tk.Button] = []

        self._construire_interface()
        self.nouvelle_partie()

    def _construire_interface(self) -> None:
        tk.Label(
            self.fenetre,
            text="MORPION",
            font=("Georgia", 24, "bold"),
            bg=self.COULEUR_FOND,
            fg=self.COULEUR_TEXTE,
        ).pack(padx=28, pady=(24, 4))

        tk.Label(
            self.fenetre,
            textvariable=self.message,
            font=("Segoe UI", 12),
            bg=self.COULEUR_FOND,
            fg=self.COULEUR_TEXTE,
        ).pack(pady=(0, 14))

        choix_mode = tk.Frame(self.fenetre, bg=self.COULEUR_FOND)
        choix_mode.pack(pady=(0, 16))
        for valeur, texte in (("ordi", "Contre l'ordinateur"), ("pvp", "Deux joueurs")):
            tk.Radiobutton(
                choix_mode,
                text=texte,
                variable=self.mode,
                value=valeur,
                command=self.nouvelle_partie,
                font=("Segoe UI", 10),
                bg=self.COULEUR_FOND,
                fg=self.COULEUR_TEXTE,
                activebackground=self.COULEUR_FOND,
                selectcolor=self.COULEUR_CASE,
            ).pack(side=tk.LEFT, padx=8)

        grille = tk.Frame(self.fenetre, bg=self.COULEUR_TEXTE, padx=3, pady=3)
        grille.pack(padx=28)
        for index in range(9):
            bouton = tk.Button(
                grille,
                text="",
                command=lambda index=index: self.jouer_case(index),
                font=("Segoe UI", 30, "bold"),
                width=3,
                height=1,
                bd=0,
                relief=tk.FLAT,
                bg=self.COULEUR_CASE,
                activebackground="#eee7d9",
                fg=self.COULEUR_TEXTE,
            )
            bouton.grid(row=index // 3, column=index % 3, padx=2, pady=2)
            self.boutons.append(bouton)

        tk.Button(
            self.fenetre,
            text="Nouvelle partie",
            command=self.nouvelle_partie,
            font=("Segoe UI", 11, "bold"),
            bg=self.COULEUR_TEXTE,
            fg="white",
            activebackground="#3c4d59",
            activeforeground="white",
            bd=0,
            padx=18,
            pady=8,
        ).pack(pady=24)

    def nouvelle_partie(self) -> None:
        """Réinitialise la grille et le joueur courant."""
        self.plateau = [" "] * 9
        self.joueur = "X"
        self.partie_terminee = False
        for bouton in self.boutons:
            bouton.configure(text="", state=tk.NORMAL, fg=self.COULEUR_TEXTE)
        self.message.set("À vous de jouer : choisissez une case")

    def jouer_case(self, index: int) -> None:
        """Place le symbole du joueur après un clic valide."""
        if self.partie_terminee or self.plateau[index] != " " or (self.mode.get() == "ordi" and self.joueur == "O"):
            return

        self._placer_symbole(index)
        if self._verifier_fin_de_partie():
            return

        self.joueur = "O" if self.joueur == "X" else "X"
        if self.mode.get() == "ordi" and self.joueur == "O":
            self.message.set("L'ordinateur réfléchit...")
            self.fenetre.after(350, self.jouer_ordinateur)
        else:
            self.message.set(f"Au tour du joueur {self.joueur}")

    def jouer_ordinateur(self) -> None:
        """Joue le coup de l'ordinateur après un court délai."""
        if self.partie_terminee:
            return
        index = choisir_case_ordinateur(self.plateau)
        self._placer_symbole(index)
        if self._verifier_fin_de_partie():
            return
        self.joueur = "X"
        self.message.set("À vous de jouer : choisissez une case")

    def _placer_symbole(self, index: int) -> None:
        self.plateau[index] = self.joueur
        couleur = self.COULEUR_X if self.joueur == "X" else self.COULEUR_O
        self.boutons[index].configure(text=self.joueur, fg=couleur, state=tk.DISABLED)

    def _verifier_fin_de_partie(self) -> bool:
        """Met à jour le statut et bloque la grille si la partie est finie."""
        if a_gagne(self.plateau, self.joueur):
            self.partie_terminee = True
            self.message.set(f"Le joueur {self.joueur} a gagné !")
            return True
        if plateau_plein(self.plateau):
            self.partie_terminee = True
            self.message.set("Match nul !")
            return True
        return False


def jouer_graphique() -> None:
    """Lance la version graphique du jeu."""
    fenetre = tk.Tk()
    InterfaceMorpion(fenetre)
    fenetre.mainloop()


if __name__ == "__main__":
    jouer_graphique()