from tools.pubchem_tool import PubChemTool
from tools.drug_interaction_tool import DrugInteractionTool

pubchem = PubChemTool()

print(pubchem.get_compound_info("aspirin"))

interaction = DrugInteractionTool()

print(interaction.check_interaction("aspirin", "warfarin"))