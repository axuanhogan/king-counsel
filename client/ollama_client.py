import numpy as np
import requests

class OllamaClient:
    def __init__(self, host: str, port: int, embed_model: str, chat_model: str):
        self.host = host.rstrip("/")
        self.port = port
        self.embed_model = embed_model
        self.chat_model = chat_model

    def embed(self, text: str) -> np.ndarray:
        r = requests.post(
            f"{self.host}:{self.port}/api/embeddings",
            json = {"model": self.embed_model, "prompt": text},
            timeout = 60,
        )
        r.raise_for_status()

        return np.asarray(r.json()["embedding"], dtype = np.float32)

    def generate(self, prompt: str, system: str | None = None) -> str:
        payload = {
            "model": self.chat_model,
            "prompt": prompt,
            "stream": False,
        }

        if system:
            payload["system"] = system

        r = requests.post(f"{self.host}:{self.port}/api/generate", json = payload, timeout = 300)
        r.raise_for_status()

        return r.json()["response"]
