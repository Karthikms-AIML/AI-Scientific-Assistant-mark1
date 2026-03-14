from agents.base_agent import BaseAgent
from tools.drug_interaction_tool import DrugInteractionTool

class DPEAAgent(BaseAgent):

    def __init__(self):
        self.interaction_tool = DrugInteractionTool()

        role = """
You are the Doctor's Prescription Evaluation Agent.

Responsibilities:
- Evaluate drug safety
- Check drug interactions
- Verify pharmaceutical claims
- Provide evidence-based medical reasoning

You assist doctors but do not prescribe medication.
"""

        super().__init__(role)

def check_interaction(self, drug1, drug2):

    return self.interaction_tool.check_interaction(drug1, drug2)