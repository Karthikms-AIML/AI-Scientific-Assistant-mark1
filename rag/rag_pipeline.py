from rag.retriever import Retriever
from rag.llm_engine import LLMEngine


class RAGPipeline:

    def __init__(self):

        self.retriever = Retriever()
        self.llm = LLMEngine()

    def build_prompt(self, query, documents):

        context = "\n\n".join(documents)

        prompt = f"""
You are an AI scientific assistant supporting chemists and doctors.

Use the provided scientific context to answer the question accurately.

Context:
{context}

Question:
{query}

Instructions:
- Explain your reasoning clearly.
- Use evidence from the context.
- Avoid speculation.
- Provide scientifically accurate information.

Answer:
"""

        return prompt

    def run(self, query):

        docs = self.retriever.retrieve(query)

        prompt = self.build_prompt(query, docs)

        answer = self.llm.generate(prompt)

        return {
            "answer": answer,
            "retrieved_docs": docs
        }