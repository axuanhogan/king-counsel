import json
import os
import sqlite3
import numpy as np

class VectorStore:
    def __init__(self, db_path: str):
        dir_name = os.path.dirname(db_path)

        if dir_name:
            os.makedirs(dir_name, exist_ok = True)

        self.conn = sqlite3.connect(db_path)
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS documents (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                doc_key   TEXT UNIQUE,
                content   TEXT NOT NULL,
                metadata  TEXT,
                embedding BLOB NOT NULL,
                dim       INTEGER NOT NULL
            )
            """
        )
        self.conn.commit()

    def count(self) -> int:
        return self.conn.execute("SELECT COUNT(*) FROM documents").fetchone()[0]

    def upsert(self, doc_key: str, content: str, metadata: dict, embedding: np.ndarray) -> None:
        blob = embedding.astype(np.float32).tobytes()
        self.conn.execute(
            """
            INSERT INTO documents (doc_key, content, metadata, embedding, dim)
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(doc_key) DO UPDATE SET
                content   = excluded.content,
                metadata  = excluded.metadata,
                embedding = excluded.embedding,
                dim       = excluded.dim
            """,
            (
                doc_key,
                content,
                json.dumps(metadata, ensure_ascii = False),
                blob,
                int(embedding.shape[0]),
            ),
        )
        self.conn.commit()

    def search(self, query_vec: np.ndarray, top_k: int) -> list[tuple[str, str, dict, float]]:
        rows = self.conn.execute(
            "SELECT doc_key, content, metadata, embedding FROM documents"
        ).fetchall()

        if not rows:
            return []

        q = query_vec.astype(np.float32)
        q_norm = q / (np.linalg.norm(q) + 1e-9)

        scored: list[tuple[str, str, dict, float]] = []
        for doc_key, content, metadata, blob in rows:
            v = np.frombuffer(blob, dtype = np.float32)
            v_norm = v / (np.linalg.norm(v) + 1e-9)
            score = float(np.dot(q_norm, v_norm))
            scored.append((doc_key, content, json.loads(metadata or "{}"), score))

        scored.sort(key = lambda x: x[3], reverse = True)

        return scored[:top_k]
