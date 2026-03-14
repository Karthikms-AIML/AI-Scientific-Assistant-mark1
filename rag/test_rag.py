from rag.retriever import Retriever

retriever = Retriever()

query = "What are the risks of aspirin with warfarin?"

docs = retriever.retrieve(query)

print("Retrieved Documents:\n")

for d in docs:
    print(d)
    print("\n---\n")