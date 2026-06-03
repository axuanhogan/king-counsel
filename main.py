import json
import os
import sqlite3
import numpy as np
import requests

from dataclasses import dataclass
from typing import Iterable
from dotenv import load_dotenv

from configuration import Config
from client import OllamaClient
from store import VectorStore
import clash_royale_util

CONFIG = Config()
SYSTEM_PROMPT = (
    "You are a Clash Royale strategy advisor. Please answer users' questions based solely on the card information provided below."
    "If the information is insufficient, please clearly state the missing data and do not fabricate card stats."
)

def main() -> None:
    def ingest(ollama: OllamaClient, store: VectorStore, cards: Iterable[dict]) -> None:
        for card in cards:
            text = card_to_text(card)
            vec = ollama.embed(text)
            store.upsert(
                doc_key=card.get("name") or str(card.get("id")),
                content=text,
                metadata={"id": card.get("id"), "elixirCost": card.get("elixirCost")},
                embedding=vec,
            )

    def answer(cfg: Config, ollama: OllamaClient, store: VectorStore, question: str) -> str:
        q_vec = ollama.embed(question)
        hits = store.search(q_vec, top_k=cfg.top_k)

        context_block = "\n".join(
            f"- (Similarity {score:.3f}) {content}" for _, content, _, score in hits
        )
        prompt = (
            f"Card Information（Search top-{cfg.top_k}）：\n{context_block}\n\n"
            f"User Question：{question}\n\n"
            f"Please answer based on the information."
        )
        return ollama.generate(prompt, system=SYSTEM_PROMPT)

    ollama = OllamaClient(CONFIG.ollama_host, CONFIG.embed_model, CONFIG.chat_model)
    store = VectorStore(CONFIG.db_path)

    if store.count() == 0:
        print("First execution: Fetch cards from the Clash Royale Developer API and build a vector data table ...")
        cards = fetch_cards(CONFIG)
        ingest(ollama, store, cards)
        print(f"{store.count()} cards have been written")
    else:
        print(
            f"The vector data table already contains {store.count()} entries; skip ingest."
            f"（Please delete {CONFIG.db_path} if you need to rebuild.）"
        )

    question = "What cards cost 3 or less and are good for defense? Please give me some suggestions."
    print(f"\nQuestion：{question}")
    print("---")
    print(answer(CONFIG, ollama, store, question))


if __name__ == "__main__":
    main()
