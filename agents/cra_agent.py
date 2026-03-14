from agents.base_agent import BaseAgent
from tools.pubchem_tool import PubChemTool
from tools.rdkit_tool import RDKitTool

class CRAAgent(BaseAgent):

    def __init__(self):
        self.pubchem = PubChemTool()
        self.rdkit = RDKitTool()

        role = """
You are the Chemistry Research Agent.

Responsibilities:
- Analyze chemical compounds
- Explain chemical properties
- Evaluate toxicity and environmental risk
- Reason about conceptual reactions

Avoid giving laboratory synthesis procedures.
"""

        super().__init__(role)

def analyze_compound(self, compound):

    info = self.pubchem.get_compound_info(compound)

    if info is None:
        return "Compound information not found."

    analysis = self.rdkit.analyze_smiles(info["smiles"])

    return {
        "formula": info["formula"],
        "weight": info["weight"],
        "analysis": analysis
    }