from rules.base import Rule
from rules.utils import split_sentences

ANTONYM_PAIRS = [
    ("static", "dynamic"),
    ("always", "never"),
    ("true", "false"),
    ("safe", "unsafe"),
]

class InternalContradictionRule(Rule):
    id = "INTERNAL_001"
    description = "Detects internal logical contradictions"

    def check(self, text):
        findings = []

        for idx, sentence in split_sentences(text):
            s = sentence.lower()

            for a, b in ANTONYM_PAIRS:
                if a in s and b in s:
                    findings.append({
                        "rule_id": self.id,
                        "type": "INTERNAL_CONTRADICTION",
                        "details": f"'{a}' vs '{b}'",
                        "sentence": sentence,
                        "sentence_index": idx,
                        "severity": 0.7
                    })

        return findings
