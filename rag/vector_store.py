import chromadb
from chromadb.config import Settings

class VectorStore:
    def __init__(self):
        self.client = chromadb.Client(
            Settings(
                persist_directory="vector_db",
                anonymized_telemetry=False
            )
        )

        self.collection = self.client.get_or_create_collection(
            name="scientific_knowledge"
        )

    def add_documents(self, documents, embeddings):
        ids = [str(i) for i in range(len(documents))]

        self.collection.add(
            documents=documents,
            embeddings=embeddings,
            ids=ids
        )

    def search(self, query_embedding, top_k=5):

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )

        return results["documents"][0]