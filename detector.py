class HallucinationDetector:
    def __init__(self):
        self.rules = []

    def register_rule(self, rule):
        self.rules.append(rule)

    def analyze(self, text):
        findings = []
        total_severity = 0.0

        for rule in self.rules:
            results = rule.check(text)
            for r in results:
                findings.append(r)
                total_severity += r.get("severity", 0)

        risk_score = min(1.0, round(total_severity, 2))

        if risk_score >= 0.75:
            level = "HIGH"
        elif risk_score >= 0.4:
            level = "MEDIUM"
        else:
            level = "LOW"

        return {
            "risk_score": risk_score,
            "risk_level": level,
            "findings": findings
        }
