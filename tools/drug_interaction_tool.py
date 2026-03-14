class DrugInteractionTool:

    interactions = {
        ("aspirin", "warfarin"): "High bleeding risk due to anticoagulant effects.",
        ("ibuprofen", "aspirin"): "Ibuprofen may reduce the cardioprotective effect of aspirin.",
        ("metformin", "alcohol"): "Increased risk of lactic acidosis."
    }

    def check_interaction(self, drug1, drug2):

        pair = (drug1.lower(), drug2.lower())

        reverse = (drug2.lower(), drug1.lower())

        if pair in self.interactions:
            return self.interactions[pair]

        if reverse in self.interactions:
            return self.interactions[reverse]

        return "No known interaction found in local database."