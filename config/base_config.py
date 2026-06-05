import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass
class BaseConfig:
    # Ollama
    ollama_host: str = os.getenv("OLLAMA_HOST")
    ollama_port: str = os.getenv("OLLAMA_PORT")
    chat_model: str = os.getenv("OLLAMA_CHAT_MODEL")
    embed_model: str = os.getenv("OLLAMA_EMBED_MODEL")

    # Clash Royale
    cr_api_base: str = os.getenv("CR_API_BASE")
    cr_api_token: str = os.getenv("CR_API_TOKEN")

    # SQLite
    db_path: str = os.getenv("DB_PATH")

    # RAG
    top_k: int = int(os.getenv("RAG_TOP_K"))
