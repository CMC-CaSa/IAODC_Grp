"""Support stagiaire 014 : comparer deux LLM de façon équitable

Objectif  : prouver qu'un modèle est meilleur, et ne pas se tromper soi-même.
Prérequis : support 007.
Lancer    : python support_stagiaire_014_llm_comparer_deux_modeles.py   (aucune installation)

POURQUOI
--------
Un projet de l'organisation annonçait 0 % pour le modèle de base et 55 % pour le modèle
ajusté. Mais la consigne ne donnait ni la liste des réponses possibles, ni le format attendu :
le modèle de base ne pouvait pas les deviner. Ce 0 % mesurait la consigne, pas le modèle.

ARCHITECTURE : tout est identique, sauf le modèle
-------------------------------------------------

                         mêmes questions (jamais vues à l'entraînement)
                         même consigne, même format demandé
                                   |
                     +-------------+-------------+
                     v                           v
                 modèle A                    modèle B
                     |                           |
                     +------> [ normaliser ] <---+      « Rabat. » = « rabat »
                                   |
                             [ même barème ]
                                   |
                     écart + INTERVALLE de confiance --> contient 0 ? on ne peut pas conclure
"""

from __future__ import annotations

import random
import re

QUESTIONS = {
    "Capitale du Maroc ?": "rabat", "2 + 2 ?": "4", "Capitale de la France ?": "paris",
    "Couleur du ciel sans nuage ?": "bleu", "3 x 5 ?": "15", "Capitale de l'Espagne ?": "madrid",
}


# ── Deux faux modèles, pour que l'expérience soit la même pour tous ─────────
def modele_base(question: str, consigne: str) -> str:
    reponse = {"3 x 5 ?": "35"}.get(question, QUESTIONS[question])  # il se trompe une fois
    return reponse.capitalize() if "un seul mot" in consigne else f"La réponse est {reponse.capitalize()}."


def modele_ajuste(question: str, consigne: str) -> str:
    return {"Capitale de l'Espagne ?": "barcelone"}.get(question, QUESTIONS[question])  # une erreur aussi


def normaliser(reponse: str) -> str:
    return re.sub(r"[^\w ]", "", reponse).strip().lower()


def noter(modele, consigne: str) -> list[int]:
    """1 si la réponse est juste, 0 sinon, question par question."""
    return [int(normaliser(modele(q, consigne)) == attendu) for q, attendu in QUESTIONS.items()]


def pourcentage(notes: list[int]) -> float:
    return 100 * sum(notes) / len(notes)


def intervalle_de_l_ecart(notes_a: list[int], notes_b: list[int], tirages: int = 5000) -> tuple[float, float]:
    """Intervalle à 95 % de (B - A), par bootstrap.

    Idée : on refait le test des milliers de fois en retirant des questions au hasard (avec
    remise). On garde les PAIRES : A et B ont répondu aux mêmes questions.
    """
    hasard = random.Random(0)
    ecarts = [b - a for a, b in zip(notes_a, notes_b)]
    moyennes = sorted(100 * sum(hasard.choices(ecarts, k=len(ecarts))) / len(ecarts) for _ in range(tirages))
    return moyennes[int(0.025 * tirages)], moyennes[int(0.975 * tirages) - 1]


def conclusion(bas: float, haut: float) -> str:
    if bas > 0:
        return "B est meilleur"
    return "A est meilleur" if haut < 0 else "on ne peut pas conclure"


# ── EXERCICE ────────────────────────────────────────────────────────────────
def questions_deja_vues(entrainement: list[str], test: list[str]) -> float:
    """À TOI : le pourcentage des questions de TEST déjà présentes dans l'entraînement.

    Compare les textes après normaliser(). Test vide : 0.0. Au-dessus de 0, la comparaison
    favorise le modèle entraîné sur ces questions.
    """
    raise NotImplementedError


def verifier_exercice() -> None:
    try:
        assert questions_deja_vues(["Quelle heure ?"], ["quelle heure", "Quel jour ?"]) == 50, "1 sur 2 : 50"
        assert questions_deja_vues(["a"], []) == 0.0, "test vide : 0.0"
        print("Exercice : réussi !")
    except NotImplementedError:
        print("Exercice : à faire. Complète questions_deja_vues().")
    except (AssertionError, ZeroDivisionError) as erreur:
        print(f"Exercice : pas encore. {erreur}")


def main() -> None:
    injuste = pourcentage(noter(modele_base, "")), pourcentage(noter(modele_ajuste, ""))
    print(f"INJUSTE   (format jamais expliqué) : base {injuste[0]:.0f} %, ajusté {injuste[1]:.0f} %")
    assert injuste[0] == 0

    consigne = "Réponds en un seul mot."
    base, ajuste = noter(modele_base, consigne), noter(modele_ajuste, consigne)
    bas, haut = intervalle_de_l_ecart(base, ajuste)
    print(f"ÉQUITABLE (même consigne)          : base {pourcentage(base):.0f} %, ajusté {pourcentage(ajuste):.0f} %")
    print(f"Écart entre {bas:.0f} et {haut:.0f} points : {conclusion(bas, haut)}.")
    assert pourcentage(base) == pourcentage(ajuste) and conclusion(bas, haut) == "on ne peut pas conclure"

    print("\nEffet du nombre de questions, pour 70 % contre 80 % de bonnes réponses :")
    for n in (20, 200, 2000):
        # Les 10 points d'écart viennent de 20 % de questions gagnées et 10 % perdues par B.
        a = [1] * (n * 7 // 10) + [0] * (n * 3 // 10)
        b = [0] * (n // 10) + [1] * (n * 8 // 10) + [0] * (n // 10)
        bas, haut = intervalle_de_l_ecart(a, b, tirages=1000)
        print(f"  {n:>5} questions : écart entre {bas:>4.0f} et {haut:>3.0f} points : {conclusion(bas, haut)}")
    print()
    verifier_exercice()


if __name__ == "__main__":
    main()

# À RETENIR
#   1. Même consigne, mêmes questions, même barème. Un score de 0 % est d'abord suspect.
#   2. Un écart sans intervalle ni nombre de questions ne veut rien dire.
#   3. Lis toi-même 20 réponses avant de croire un pourcentage.
# EN ENTRETIEN : « Comment prouves-tu que ton fine-tuning a servi à quelque chose ? »
