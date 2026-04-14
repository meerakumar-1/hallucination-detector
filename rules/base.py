class Rule:
    id = "BASE_RULE"
    description = "Base rule"

    def check(self, text):
        """
        Must return a LIST of findings.
        """
        raise NotImplementedError
