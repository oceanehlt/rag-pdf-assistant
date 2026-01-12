# rag-pdf-assistant

MVP: ingest PDFs -> chunk -> build embeddings -> retrieve -> answer with sourced snippets.

- If no relevant evidence is found, the service should respond: "No evidence found for the query."

How to run locally:
- install requirements: `python -m pip install -r requirements.txt`
- run example scripts in `src/`

## Tests

- Installer les dépendances de test : `python -m pip install -r requirements.test.txt`
- Lancer : `pytest -q`

