from agents.cra_agent import CRAAgent
from agents.ddra_agent import DDRAAgent
from agents.dpea_agent import DPEAAgent


class AgentRouter:

    def __init__(self):

        self.cra = CRAAgent()
        self.ddra = DDRAAgent()
        self.dpea = DPEAAgent()

    def route(self, query):

        query_lower = query.lower()

        if "compound" in query_lower or "chemical" in query_lower:
            return self.cra.run(query)

        elif "drug discovery" in query_lower or "molecule" in query_lower:
            return self.ddra.run(query)

        elif "drug" in query_lower or "interaction" in query_lower:
            return self.dpea.run(query)

        else:
            return "Unable to determine which agent should handle the query."