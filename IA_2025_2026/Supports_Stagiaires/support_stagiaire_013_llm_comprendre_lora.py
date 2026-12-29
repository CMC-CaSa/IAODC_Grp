"""Support stagiaire 013 : comprendre LoRA avec une petite matrice

Objectif  : savoir ce que fait un fine-tuning LoRA, et quoi publier à la fin.
Prérequis : multiplication de matrices, bases de NumPy.
Installer : pip install numpy
Lancer    : python support_stagiaire_013_llm_comprendre_lora.py

POURQUOI
--------
Réentraîner un LLM entier demande des cartes graphiques très chères. LoRA garde le modèle
intact et apprend une petite CORRECTION. Dans l'organisation, un projet a envoyé 177 Mo de
sauvegardes d'entraînement dans Git : comprendre LoRA, c'est savoir quoi garder.

ARCHITECTURE
------------

                  entrée x
                     |
          +----------+-----------+
          |                      |
    [ W : d x d ]          [ B : d x r ]     r = le RANG, petit (4, 8, 16...)
      GELÉE                     |
      (jamais modifiée)    [ A : r x d ]     seules A et B apprennent
          |                      |
          +--------( + )---------+
                     |
                  sortie = x (W + B A)

    Au départ B = 0, donc B A = 0 : le modèle modifié commence identique à l'original.
"""

from __future__ import annotations

import numpy as np

DIMENSION, RANG = 64, 4


def creer_probleme(hasard: np.random.Generator) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """W est « pré-entraînée ». La nouvelle tâche demande W + une correction simple (rang 4)."""
    W = hasard.normal(size=(DIMENSION, DIMENSION)) / np.sqrt(DIMENSION)
    correction = hasard.normal(size=(DIMENSION, RANG)) @ hasard.normal(size=(RANG, DIMENSION)) / DIMENSION
    X = hasard.normal(size=(512, DIMENSION))
    return W, X, X @ (W + correction)


def erreur(prediction: np.ndarray, cible: np.ndarray) -> float:
    return float(np.mean((prediction - cible) ** 2))


def entrainer_lora(W: np.ndarray, X: np.ndarray, Y: np.ndarray, rang: int, etapes: int = 3000,
                   pas: float = 0.05) -> tuple[np.ndarray, np.ndarray, list[float]]:
    """Descente de gradient sur A et B seulement. W n'est jamais modifiée."""
    B = np.zeros((W.shape[0], rang))
    A = np.random.default_rng(1).normal(size=(rang, W.shape[1])) / np.sqrt(rang)
    residu_de_W = X @ W - Y  # ne change pas : W est gelée
    historique = []
    for _ in range(etapes):
        ecart = residu_de_W + X @ B @ A
        historique.append(float(np.mean(ecart**2)))
        commun = X.T @ ecart / len(X)
        gradient_B, gradient_A = commun @ A.T, B.T @ commun
        B -= pas * gradient_B
        A -= pas * gradient_A
    return A, B, historique


# ── EXERCICE ────────────────────────────────────────────────────────────────
def parametres_lora(entree: int, sortie: int, rang: int) -> int:
    """À TOI : le nombre de valeurs apprises par LoRA pour une matrice entree x sortie.

    Indice : B est de taille entree x rang, et A de taille rang x sortie.
    """
    raise NotImplementedError


def verifier_exercice() -> None:
    try:
        assert parametres_lora(64, 64, 4) == 512, "64 x 4 + 4 x 64 = 512"
        assert parametres_lora(4096, 1024, 8) == 40_960, "les deux dimensions peuvent être différentes"
        print("Exercice : réussi !")
    except NotImplementedError:
        print("Exercice : à faire. Complète parametres_lora().")
    except AssertionError as erreur_:
        print(f"Exercice : pas encore. {erreur_}")


def main() -> None:
    W, X, Y = creer_probleme(np.random.default_rng(0))
    W_avant = W.copy()
    print(f"{'étape':>8}  {'erreur':>10}")
    A, B, historique = entrainer_lora(W, X, Y, RANG)
    for etape in (0, 200, 1000, len(historique) - 1):
        print(f"{etape:>8}  {historique[etape]:>10.6f}")

    assert np.array_equal(W, W_avant)  # le modèle d'origine est intact
    assert np.isclose(historique[0], erreur(X @ W, Y))  # au départ : identique au modèle d'origine
    assert historique[-1] < historique[0] / 1000
    # Fusionner pour la production : une seule matrice, donc aucun calcul en plus.
    assert np.allclose(X @ (W + B @ A), X @ W + X @ B @ A)

    print(f"\nValeurs dans W : {W.size}   |   apprises par LoRA : {A.size + B.size} ({(A.size + B.size) / W.size:.0%})")
    print("Plus la matrice est grande, plus l'écart grandit : 0,4 % pour 4096 x 4096 au rang 8.\n")

    trop_petit = entrainer_lora(W, X, Y, rang=1)[2][-1]
    print(f"Avec un rang de 1, l'erreur finale reste à {trop_petit:.6f} : la correction est trop simple.\n")
    assert trop_petit > 100 * historique[-1]
    verifier_exercice()


if __name__ == "__main__":
    main()

# À RETENIR
#   1. On publie l'ADAPTATEUR final (A et B, quelques Mo), sur Hugging Face. Pas les
#      checkpoints intermédiaires, et rien de tout cela dans Git.
#   2. Un adaptateur ne marche qu'avec SON modèle de base : note son nom et sa version.
#   3. Avant de fine-tuner, essaie un meilleur prompt, des exemples, puis un RAG (support 011).
# EN ENTRETIEN : « Pourquoi LoRA plutôt qu'un entraînement complet ? »
