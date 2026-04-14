from rules.base import Rule
from rules.utils import split_sentences

CONFIDENCE_PATTERNS = {
    "ABSOLUTE_CERTAINTY": [
        "definitely",
        "without question",
        "guaranteed",
        "always",
        "never"
    ],
    "PROOF_CLAIMS": [
        "it is proven",
        "research shows",
        "my research shows"
    ]
}

STRONG_EVIDENCE_MARKERS = [
    "http://",
    "https://",
    "doi:",
    "according to "
]

class OverconfidenceRule(Rule):
    id = "CONF_001"
    description = "Detects overconfident claims without local evidence"

    def check(self, text):
        findings = []

        for idx, sentence in split_sentences(text):
            s = sentence.lower()

            has_evidence = any(m in s for m in STRONG_EVIDENCE_MARKERS)

            for category, phrases in CONFIDENCE_PATTERNS.items():
                for phrase in phrases:
                    if phrase in s and not has_evidence:
                        findings.append({
                            "rule_id": self.id,
                            "type": "OVERCONFIDENT_CLAIM",
                            "category": category,
                            "phrase": phrase,
                            "sentence": sentence,
                            "sentence_index": idx,
                            "severity": 0.5
                        })

        return findings
