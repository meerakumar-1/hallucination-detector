import re
from rules.base import Rule
from rules.utils import split_sentences

KNOWN_RANGES = {
    "GPT-4": (2023, 2024),
    "World War II": (1939, 1945),
}

class DateContradictionRule(Rule):
    id = "DATE_001"
    description = "Detects impossible or inconsistent dates"

    def check(self, text):
        findings = []

        for idx, sentence in split_sentences(text):
            s = sentence.lower()
            years = re.findall(r"\b(?:19|20)\d{2}\b", sentence)
            years = [int(y) for y in years]

            for event, (start, end) in KNOWN_RANGES.items():
                if event.lower() in s:
                    for year in years:
                        if year < start or year > end:
                            findings.append({
                                "rule_id": self.id,
                                "type": "DATE_CONTRADICTION",
                                "event": event,
                                "year": year,
                                "expected_range": (start, end),
                                "sentence": sentence,
                                "sentence_index": idx,
                                "severity": 0.9
                            })

        return findings
