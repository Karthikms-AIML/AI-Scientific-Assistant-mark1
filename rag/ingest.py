import os
from rag.embedder import Embedder
from rag.vector_store import VectorStore

DATA_FOLDER = "data"

def load_documents():

    documents = []

    for root, _, files in os.walk(DATA_FOLDER):

        for file in files:

            if file.endswith(".txt"):

                path = os.path.join(root, file)

                with open(path, "r", encoding="utf-8") as f:
                    text = f.read()

                documents.append(text)

    return documents


def ingest_documents():

    embedder = Embedder()
    vector_store = VectorStore()

    docs = load_documents()

    embeddings = embedder.embed_documents(docs)

    vector_store.add_documents(docs, embeddings)

    print(f"Ingested {len(docs)} documents")


if __name__ == "__main__":
    ingest_documents()