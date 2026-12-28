# Supports stagiaires

Des fichiers Python courts, pour passer du code de cours au code attendu en entreprise.
Chaque fichier explique une notion avec un schéma, un exemple qui tourne, un exercice qui se
vérifie tout seul et une question d'entretien. Une carte PDF d'une page résume chaque notion.

## Comment travailler

1. Lis la carte PDF : une page avec le schéma, l'exemple et le vocabulaire.
2. Lance le fichier Python du même nom et compare le résultat avec le code.
3. Complète la fonction marquée **À TOI**, puis relance : le fichier te dit si c'est réussi.
4. Réponds à voix haute à la question d'entretien.

Depuis ce dossier :

```bash
pip install numpy
python support_stagiaire_013_llm_comprendre_lora.py
```

Python 3.9 ou plus récent. Aucun compte ni clé d'API.

## Le parcours complet

Les 20 supports sont répartis dans les dépôts de l'organisation. Suis les numéros.

| N° | Thème | Notion | Où |
|---|---|---|---|
| 001 | Bases pro | Fonctions, types, chemins, `main()` | [IA_103_Projets](https://github.com/CMC-CaSa/IA_103_Projets) |
| 002 | Bases pro | Exceptions, nouvelles tentatives, logs | [IA_103_Projets](https://github.com/CMC-CaSa/IA_103_Projets) |
| 003 | Bases pro | Tests, pytest, TDD | [IA_103_Projets](https://github.com/CMC-CaSa/IA_103_Projets) |
| 004 | Bases pro | Git, secrets, données personnelles | [IA_103_Projets](https://github.com/CMC-CaSa/IA_103_Projets) |
| 005 | Data et ML | Nettoyer avec pandas | [IA_Grps](https://github.com/CMC-CaSa/IA_Grps) |
| 006 | Data et ML | Pipeline, fuite de données | [IA_Grps](https://github.com/CMC-CaSa/IA_Grps) |
| 007 | Data et ML | Précision, rappel, seuil, coût | [IA_Grps](https://github.com/CMC-CaSa/IA_Grps) |
| 008 | MLOps | Registre de modèles, mise en production, retour arrière | [IA_Grps](https://github.com/CMC-CaSa/IA_Grps) |
| 009 | MLOps | Surveillance, dérive (PSI) | [IA_Grps](https://github.com/CMC-CaSa/IA_Grps) |
| 010 | NLP | Tokens, négation, mots entiers | [IAODC_NLP_101](https://github.com/CMC-CaSa/IAODC_NLP_101) |
| 011 | NLP | RAG sans bibliothèque | [IAODC_NLP_101](https://github.com/CMC-CaSa/IAODC_NLP_101) |
| 012 | NLP | API sécurisée, codes HTTP | [IAODC_NLP_101](https://github.com/CMC-CaSa/IAODC_NLP_101) |
| 013 | LLM | LoRA expliqué avec une matrice | [Carte PDF](support_stagiaire_013_llm_comprendre_lora.pdf) et [exercice Python](support_stagiaire_013_llm_comprendre_lora.py) |
| 014 | LLM | Comparer deux modèles équitablement | [Carte PDF](support_stagiaire_014_llm_comparer_deux_modeles.pdf) et [exercice Python](support_stagiaire_014_llm_comparer_deux_modeles.py) |
| 015 | LLMOps | Prompts versionnés, budget, cache, contrôles | [Carte PDF](support_stagiaire_015_llmops_en_production.pdf) et [exercice Python](support_stagiaire_015_llmops_en_production.py) |
| 016 | Big Data | MapReduce, shuffle, data skew | [Big_data](https://github.com/CMC-CaSa/Big_data) |
| 017 | Big Data | Kafka, offsets, idempotence | [Big_data](https://github.com/CMC-CaSa/Big_data) |
| 018 | Big Data | ETL relançable, bronze / argent / or | [Big_data](https://github.com/CMC-CaSa/Big_data) |
| 019 | Industrie | Maintenance prédictive : capteurs, coût des pannes | [Big_data](https://github.com/CMC-CaSa/Big_data) |
| 020 | Industrie | Tri des réclamations clients : NLP et humain | [IAODC_NLP_101](https://github.com/CMC-CaSa/IAODC_NLP_101) |

Les exemples sont volontairement petits, et les données sont inventées ou simulées. Ils servent à
comprendre le principe, pas à remplacer les outils cités (Spark, Kafka, MLflow, FastAPI).
