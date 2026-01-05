import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
import uuid

class LongTermMemory:
    def __init__(self):
        self.client = chromadb.Client(
            Settings(
                persist_directory="memory_db",
                is_persistent=True,
                anonymized_telemetry=False
            )
        )

        self.collection = self.client.get_or_create_collection(
            name="chat_memory"
        )

        self.embedder = SentenceTransformer("all-MiniLM-L6-v2")

    def add_memory(self, text: str):
        print("[LONG MEMORY SAVED]:", text)

        embedding = self.embedder.encode(text).tolist()

        self.collection.add(
            documents=[text],
            embeddings=[embedding],
            ids=[str(uuid.uuid4())]
        )

    def query_memory(self, query: str, top_k: int = 3):
        embedding = self.embedder.encode(query).tolist()

        results = self.collection.query(
            query_embeddings=[embedding],
            n_results=top_k
        )

        print("[LONG MEMORY RETRIEVED]:", results["documents"])

        if results["documents"] and results["documents"][0]:
            return results["documents"][0]
        return []
