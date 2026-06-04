import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass
class BaseConfig:
    # Ollama
    ollama_host: str = os.getenv("OLLAMA_HOST", "http://localhost:11434")
    chat_model: str = os.getenv("OLLAMA_CHAT_MODEL", "gemma4:e2b")
    embed_model: str = os.getenv("OLLAMA_EMBED_MODEL", "nomic-embed-text")

    # SQLite
    db_path: str = os.getenv("DB_PATH", "db/data.db")

    # Clash Royale
    cr_api_base: str = os.getenv("CR_API_BASE")
    cr_api_token: str = os.getenv("CR_API_TOKEN")

    # RAG
    top_k: int = int(os.getenv("RAG_TOP_K", "5"))
