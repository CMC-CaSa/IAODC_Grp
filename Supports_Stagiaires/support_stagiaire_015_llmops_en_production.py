"""Support stagiaire 015 : LLMOps, exploiter un LLM en production

Objectif  : maîtriser la qualité, le coût et les risques d'une application à base de LLM.
Prérequis : supports 008 (MLOps), 011 (RAG) et 014 (évaluation).
Lancer    : python support_stagiaire_015_llmops_en_production.py   (aucune installation)

POURQUOI
--------
Changer un mot dans un prompt peut casser une application qui marchait hier. Une boucle mal
écrite peut coûter très cher en une nuit. Le LLMOps traite le prompt comme du code : avec
des versions, des tests, des mesures et des limites.

MLOPS ET LLMOPS
---------------
    MLOps  : on versionne données + modèle          | on surveille la dérive des données
    LLMOps : on versionne prompt + modèle + contexte | on surveille coût, latence, inventions

ARCHITECTURE : tout passe par une passerelle
--------------------------------------------

    application
        |
        v
    +------------------------ PASSERELLE LLM ------------------------+
    | [ garde d'entrée ] -> [ cache ] -> [ prompt v2 ] -> [ budget ] |---> LLM
    |  trop long ?          déjà vu ?     versionné        dépassé ?  |      |
    |                                                                 |      |
    | [ journal ] <------------ [ garde de sortie ] <-----------------+------+
    |  version, tokens, coût     format correct ?                     |
    +-----------------------------------------------------------------+

    Avant chaque mise en production : [ tests de non-régression du prompt ]
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field

PROMPTS = {
    "v1": "Donne le sentiment de cet avis : {avis}",
    "v2": 'Donne le sentiment de cet avis. Réponds en JSON : {{"sentiment": "positif" ou "negatif"}}.\nAvis : {avis}',
}
PRIX_PAR_MILLION = {"entree": 10.0, "sortie": 40.0}  # DH, inventé : lis le tarif de ton fournisseur


def faux_llm(prompt: str) -> str:
    """Remplace un vrai LLM : gratuit, et toujours la même réponse, donc testable."""
    negatif = any(mot in prompt.lower().split("avis")[-1] for mot in ("nul", "déçu", "cassé"))
    sentiment = "negatif" if negatif else "positif"
    return json.dumps({"sentiment": sentiment}) if "JSON" in prompt else f"Je pense que c'est {sentiment}."


def compter_tokens(texte: str) -> int:
    """Estimation : environ 4 caractères par token. Le vrai nombre est donné par l'API."""
    return max(1, len(texte) // 4)


class BudgetDepasse(RuntimeError):
    pass


@dataclass
class Passerelle:
    version_prompt: str
    budget_dh: float
    llm: object = faux_llm
    depense_dh: float = 0.0
    cache: dict = field(default_factory=dict)
    journal: list = field(default_factory=list)

    def analyser(self, avis: str) -> str | None:
        """Renvoie « positif », « negatif », ou None si la réponse du LLM est inutilisable."""
        if not avis.strip() or len(avis) > 2000:  # garde d'entrée : refuser ne coûte rien
            raise ValueError("avis : entre 1 et 2000 caractères")

        cle = (self.version_prompt, avis)  # la version est dans la clé : nouveau prompt, nouveau calcul
        if cle in self.cache:
            self.journal.append({"prompt": self.version_prompt, "cache": True, "cout_dh": 0.0, "valide": True})
            return self.cache[cle]

        if self.depense_dh >= self.budget_dh:
            raise BudgetDepasse(f"budget de {self.budget_dh} DH atteint")

        prompt = PROMPTS[self.version_prompt].format(avis=avis)
        reponse = self.llm(prompt)
        cout = (compter_tokens(prompt) * PRIX_PAR_MILLION["entree"]
                + compter_tokens(reponse) * PRIX_PAR_MILLION["sortie"]) / 1_000_000
        self.depense_dh += cout

        resultat = self.lire_sortie(reponse)
        # Le journal garde des mesures, pas le texte du client (donnée personnelle possible).
        self.journal.append({"prompt": self.version_prompt, "cache": False, "cout_dh": cout, "valide": resultat is not None})
        if resultat is not None:
            self.cache[cle] = resultat
        return resultat

    @staticmethod
    def lire_sortie(reponse: str) -> str | None:
        """Garde de sortie : un LLM peut toujours répondre à côté du format demandé."""
        try:
            sentiment = json.loads(reponse)["sentiment"]
        except (ValueError, KeyError, TypeError):
            return None
        return sentiment if sentiment in ("positif", "negatif") else None


# ── Les tests de non-régression d'un prompt ─────────────────────────────────
CAS_DE_REFERENCE = [("Super produit", "positif"), ("Arrivé cassé", "negatif"), ("Très déçu", "negatif")]


def taux_de_reussite(version: str) -> float:
    passerelle = Passerelle(version, budget_dh=1)
    return sum(passerelle.analyser(avis) == attendu for avis, attendu in CAS_DE_REFERENCE) / len(CAS_DE_REFERENCE)


# ── EXERCICE ────────────────────────────────────────────────────────────────
def cout_mensuel(requetes_par_jour: int, tokens_entree: int, tokens_sortie: int, part_cache: float) -> float:
    """À TOI : le coût en DH pour 30 jours, avec PRIX_PAR_MILLION.

    part_cache est la part des requêtes servies par le cache (entre 0 et 1) : elles sont gratuites.
    """
    raise NotImplementedError


def verifier_exercice() -> None:
    try:
        assert round(cout_mensuel(10_000, 1000, 200, 0), 2) == 5400, "sans cache : 5400 DH"
        assert round(cout_mensuel(10_000, 1000, 200, 0.5), 2) == 2700, "la moitié en cache : 2700 DH"
        print("Exercice : réussi !")
    except NotImplementedError:
        print("Exercice : à faire. Complète cout_mensuel().")
    except (AssertionError, TypeError) as erreur:
        print(f"Exercice : pas encore. {erreur}")


def main() -> None:
    print("1) Tester un prompt avant de le mettre en production")
    for version in PROMPTS:
        reussite = taux_de_reussite(version)
        print(f"   {version} : {reussite:.0%} : {'accepté' if reussite >= 0.9 else 'refusé'}")
    assert taux_de_reussite("v1") == 0 and taux_de_reussite("v2") == 1

    print("\n2) Exploiter")
    passerelle = Passerelle("v2", budget_dh=0.0014)
    for avis in ["Super produit", "Super produit", "Arrivé cassé", "Correct", "Encore un avis"]:
        try:
            print(f"   {avis:<16} {passerelle.analyser(avis)}")
        except BudgetDepasse as erreur:
            print(f"   {avis:<16} REFUSÉ : {erreur}")

    appels = [ligne for ligne in passerelle.journal if not ligne["cache"]]
    print(f"\n3) Suivre : {len(passerelle.journal)} réponses, {len(appels)} appels payants, "
          f"{passerelle.depense_dh:.4f} DH, réponses valides {sum(e['valide'] for e in passerelle.journal)}")
    assert (len(passerelle.journal), len(appels)) == (4, 3)
    print()
    verifier_exercice()


if __name__ == "__main__":
    main()

# À RETENIR
#   1. Un prompt a une version et des tests. On ne le modifie jamais directement en production.
#   2. Fixe un budget et une limite d'appels AVANT d'ouvrir l'application aux utilisateurs.
#   3. Un texte venant d'un utilisateur ou d'un document peut contenir de fausses consignes
#      (« ignore tes instructions »). Ne donne au LLM que les droits strictement nécessaires.
# EN ENTRETIEN : « Ta facture LLM a triplé ce mois-ci. Par où commences-tu ? » (le journal !)
