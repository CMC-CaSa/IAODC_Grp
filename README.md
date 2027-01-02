# LLM Engineering Projects

Applied projects on large language models: LoRA fine-tuning, retrieval-augmented generation (RAG), Langflow workflows, LLM failure analysis and web scraping. The work was done by AI trainees at CMC Casablanca-Settat. Course material is in French.

The 2025/2026 work is in [`IA_2025_2026/`](IA_2025_2026/). New work for 2026/2027 goes in [`IA_2026_2027/`](IA_2026_2027/).

## Start here: WikiNLP Assistant

[**WikiNLP Assistant**](IA_2025_2026/KELLA_OMAR/WikiNLP-Assistant/) answers questions in French from Wikipedia articles and shows its sources. The maintainer wrote it as a complete example of a retrieval-augmented generation (RAG) project.

- **Search:** TF-IDF, or sentence embeddings stored with NumPy or Chroma
- **Answers:** extracts from the articles with no API key, or text written by Groq, Gemini or a local Ollama model
- **Refusal:** it declines to answer when no passage scores high enough
- **Interfaces:** Streamlit, Gradio and the command line
- **Demo data:** 400 passages from six articles, so it runs without collecting anything
- **Tests:** 117 automated tests
- **Continuous integration:** tests on Python 3.11 and 3.12, a full question-and-answer run, both web interfaces, and a Docker image that must start correctly

The continuous integration runs the application with TF-IDF search and extracted answers only. It does not try real embeddings or the external models. The [README](IA_2025_2026/KELLA_OMAR/WikiNLP-Assistant/README.md) lists the known limits (in French).

## Highlights

| Project | What it shows |
|---|---|
| [WikiNLP Assistant](IA_2025_2026/KELLA_OMAR/WikiNLP-Assistant/) | RAG assistant over Wikipedia, with tests, Docker and continuous integration |
| [LoRA fine-tuning](IA_2025_2026/Mohammed/projet_lora/) | Fine-tuning Qwen2.5-0.5B to classify IT support tickets |
| [AI Failure Forensics](<IA_2025_2026/Ziyad Mouchfiq/AI_Failure_Forensics/>) | Recording and diagnosing the failures of LLM applications |
| [Food RAG chatbot](<IA_2025_2026/Ziyad Mouchfiq/Ziyad_Food_RAG/>) | Question answering over a restaurant handbook |
| [LLM demos](IA_2025_2026/Ali_ennadafy/ai-demos-pratiques/) | Short examples of RAG, LLMs and transformers |
| [`Supports_Stagiaires/`](IA_2025_2026/Supports_Stagiaires/) | Explanatory PDF cards and Python exercises (in French) |

## About / À propos

This repository holds course work in large language models (LLMs) by AI trainees at CMC Casablanca-Settat, Morocco. Course material is in French.

**How trainees submit work:** they fork the repository, add their project in a folder of their own, and submit it through a pull request. The maintainer often opens that pull request from the trainee's fork.

**Activity on 2 January 2027:** 10 GitHub accounts other than the maintainer's have forked this repository. Work from 10 accounts was merged in the previous 12 months. This is mainly course work, not independent outside use.

**En français :** ce dépôt rassemble les travaux des stagiaires en IA de CMC Casablanca-Settat. Thème : grands modèles de langage (LLM). Chaque stagiaire fait un fork, range son projet dans son dossier et le soumet par pull request ([mode d'emploi](https://github.com/CMC-CaSa#pour-les-stagiaires)). Au 2 janvier 2027, 10 comptes GitHub autres que celui du mainteneur ont forké le dépôt, et le travail de 10 comptes a été fusionné sur les 12 derniers mois.

## Related repositories

- [big_data_engineering](https://github.com/CMC-CaSa/big_data_engineering): Hadoop, PySpark, Kafka and Flink
- [nlp_applications](https://github.com/CMC-CaSa/nlp_applications): chatbots, resume screening and sentiment analysis
- [data_science_labs](https://github.com/CMC-CaSa/data_science_labs): statistics, data analysis and deep learning labs
- [mathematics_for_data_science](https://github.com/CMC-CaSa/mathematics_for_data_science): linear algebra, statistics and Python exercises

---

## En français

Ce repository regroupe des projets, exercices et expérimentations autour du Natural Language Processing (NLP), des Large Language Models (LLMs) et du design d'interfaces avec Figma.

## Licensing / Licence

**This repository has no open-source licence.** You can read it and fork it on GitHub, but that does not allow you to reuse the files elsewhere.

| Content | Status |
|---|---|
| Course material and code by the maintainer | **No licence granted yet.** Ownership is being confirmed |
| Trainee work | Belongs to its authors. Ask them before reusing it. |
| Third-party material | Kept under its owners' terms. The WikiNLP demo corpus comes from Wikipedia, under CC BY-SA 4.0 ([notice](IA_2025_2026/KELLA_OMAR/WikiNLP-Assistant/LICENSE-DATA.md)) |
| Datasets | Each has its own terms: see [`DATASETS.md`](DATASETS.md) |

**En français :** ce dépôt n'a **pas de licence open source**. Tu peux le lire et le forker sur GitHub, mais cela ne t'autorise pas à réutiliser les fichiers ailleurs.

| Contenu | Statut |
|---|---|
| Supports et code du mainteneur | **Aucune licence accordée pour l'instant.** La titularité des droits est en cours de vérification |
| Travaux des stagiaires | Ils appartiennent à leurs auteurs. Demande-leur avant de les réutiliser. |
| Contenus de tiers | Soumis aux conditions de leurs auteurs. Le corpus de démonstration de WikiNLP vient de Wikipédia, sous CC BY-SA 4.0 ([notice](IA_2025_2026/KELLA_OMAR/WikiNLP-Assistant/LICENSE-DATA.md)) |
| Jeux de données | Chacun a ses propres conditions : voir [`DATASETS.md`](DATASETS.md) |
