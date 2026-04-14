from detector import HallucinationDetector
from rules.date_rules import DateContradictionRule
from rules.contradiction_rules import InternalContradictionRule
from rules.confidence_rules import OverconfidenceRule

def main():
    detector = HallucinationDetector()

    detector.register_rule(DateContradictionRule())
    detector.register_rule(InternalContradictionRule())
    detector.register_rule(OverconfidenceRule())

    text = """
    GPT-4 was released in 2019.
    It is definitely the best model ever without question.
    Python is static but also dynamic.
    World War II ended in 1952.
    My research paper proves this conclusively.
    """

    result = detector.analyze(text)

    print("Hallucination Risk Score:", result["risk_score"])
    print("Risk Level:", result["risk_level"])
    print("\nFindings:")
    for f in result["findings"]:
        print("-", f)

if __name__ == "__main__":
    main()
