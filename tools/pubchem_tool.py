import requests


class PubChemTool:

    BASE_URL = "https://pubchem.ncbi.nlm.nih.gov/rest/pug"

    def get_cid(self, compound_name):
        """Get compound CID from PubChem"""
        url = f"{self.BASE_URL}/compound/name/{compound_name}/cids/JSON"

        response = requests.get(url)

        if response.status_code != 200:
            return None

        data = response.json()

        try:
            return data["IdentifierList"]["CID"][0]
        except:
            return None


    def get_compound_info(self, compound_name):
        """Retrieve detailed compound properties"""

        cid = self.get_cid(compound_name)

        if cid is None:
            return None

        url = f"{self.BASE_URL}/compound/cid/{cid}/property/MolecularFormula,MolecularWeight,CanonicalSMILES,IUPACName/JSON"

        response = requests.get(url)

        if response.status_code != 200:
            return None

        data = response.json()

        try:
            props = data["PropertyTable"]["Properties"][0]

            return {
                "cid": cid,
                "name": props.get("IUPACName"),
                "formula": props.get("MolecularFormula"),
                "weight": props.get("MolecularWeight"),
                "smiles": props.get("CanonicalSMILES")
            }

        except:
            return None