from langchain_community.llms import Ollama


class LLMEngine:

    def __init__(self):

        self.llm = Ollama(
            model="phi3",
            temperature=0.2
        )

    def generate(self, prompt):

        response = self.llm.invoke(prompt)

        return response