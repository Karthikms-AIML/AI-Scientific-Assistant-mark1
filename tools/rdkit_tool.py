from rdkit import Chem
from rdkit.Chem import Descriptors


class RDKitTool:

    def analyze_smiles(self, smiles):

        mol = Chem.MolFromSmiles(smiles)

        if mol is None:
            return None

        mw = Descriptors.MolWt(mol)
        logp = Descriptors.MolLogP(mol)

        return {
            "molecular_weight": mw,
            "logP": logp
        }