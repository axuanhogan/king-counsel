## Overview
A small RAG demo: a Clash Royale strategy advisor that embeds card data with
Ollama, stores the vectors in SQLite, and answers questions over them.

## Run with Docker (recommended)

Requirements: Docker + Docker Compose, and a [Clash Royale API token](https://developer.clashroyale.com/).

1. Create your `.env` from the template and fill in the token:
   ```shell
   cp .env.example .env
   # edit .env and set CR_API_TOKEN=<your token>
   ```
2. Build and run — Ollama is bundled, models are pulled automatically on first start:
   ```shell
   docker compose up --build
   ```

The `app` container waits for Ollama to be healthy, pulls the configured chat
and embed models, ingests the cards into the SQLite vector store, then prints an
answer. The model cache and the vector DB persist in named volumes, so reruns
are fast and skip re-ingestion.

To rebuild the vector store from scratch:
```shell
docker compose down -v   # also drops the cached Ollama models
```

### Configuration

All settings are environment variables (see `.env.example`):

| Variable             | Default                          | Description                                   |
|----------------------|----------------------------------|-----------------------------------------------|
| `OLLAMA_HOST`        | `http://localhost`               | Ollama host                                   |
| `OLLAMA_PORT`        | `11434`                          | Host port mapped to the bundled Ollama        |
| `OLLAMA_CHAT_MODEL`  | `gemma4:e2b`                     | Ollama chat model                             |
| `OLLAMA_EMBED_MODEL` | `nomic-embed-text`               | Ollama embedding model                        |
| `CR_API_TOKEN`       | _(required)_                     | Clash Royale developer API token              |
| `CR_API_BASE`        | `https://api.clashroyale.com/v1` | Clash Royale API base URL                     |
| `DB_PATH`            | `/db/data.db`                    | SQLite vector store path (inside `db/` mount) |
| `RAG_TOP_K`          | `5`                              | Number of cards retrieved per query           |

> The Clash Royale token is IP-locked. When creating it, whitelist the public IP
> of the machine that will run the container.

## Run locally (without Docker)

Requirements: Python 3.12, pip, a running [Ollama](https://ollama.com), and a Clash Royale API token.

```shell
pip install -r requirements.txt
ollama pull gemma4:e2b
ollama pull nomic-embed-text
cp .env.example .env   # then set CR_API_TOKEN, and OLLAMA_HOST if not localhost
python main.py
```