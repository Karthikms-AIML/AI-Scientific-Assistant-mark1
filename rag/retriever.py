from rag.embedder import Embedder
from rag.vector_store import VectorStore


class Retriever:

    def __init__(self):

        self.embedder = Embedder()
        self.vector_store = VectorStore()

    def retrieve(self, query, top_k=5):

        query_embedding = self.embedder.embed_query(query)

        documents = self.vector_store.search(query_embedding, top_k)

        return documents