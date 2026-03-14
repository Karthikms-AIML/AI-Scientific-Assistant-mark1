from rag.rag_pipeline import RAGPipeline


class BaseAgent:

    def __init__(self, role_description):

        self.rag = RAGPipeline()
        self.role = role_description

    def run(self, query):

        result = self.rag.run(query)

        return {
            "answer": result["answer"],
            "documents": result["retrieved_docs"]
        }