import sys
import json

from detector import HallucinationDetector
from rules.date_rules import DateContradictionRule
from rules.contradiction_rules import InternalContradictionRule
from rules.confidence_rules import OverconfidenceRule


def load_text_from_file(filepath):
    """
    Reads text content from a file.
    """
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: file not found -> {filepath}")
        sys.exit(1)


def print_help():
    """
    Prints CLI usage instructions.
    """
    print("""
Usage:
  python hallucination_check.py <input_file> [options]

Options:
  --json                 Output results as JSON
  --threshold <value>    Only report if risk_score >= value
  --help                 Show this help message

Examples:
  python hallucination_check.py essay.txt
  python hallucination_check.py essay.txt --json
  python hallucination_check.py essay.txt --threshold 0.7
""")


def main():
    # Show help if no args or --help
    if len(sys.argv) < 2 or "--help" in sys.argv:
        print_help()
        return

    filepath = sys.argv[1]
    use_json = "--json" in sys.argv

    # Parse threshold
    threshold = None
    if "--threshold" in sys.argv:
        try:
            idx = sys.argv.index("--threshold")
            threshold = float(sys.argv[idx + 1])
        except Exception:
            print("Error: --threshold must be followed by a number (e.g. 0.7)")
            return

    # Load input text
    text = load_text_from_file(filepath)

    # Build detector
    detector = HallucinationDetector()
    detector.register_rule(DateContradictionRule())
    detector.register_rule(InternalContradictionRule())
    detector.register_rule(OverconfidenceRule())

    # Analyze text
    result = detector.analyze(text)

    # Apply threshold filter
    if threshold is not None and result["risk_score"] < threshold:
        print("Risk below threshold. No hallucination report.")
        return

    # JSON output
    if use_json:
        print(json.dumps(result, indent=2))
        return

    # Human-readable output
    print("\n=== Hallucination Analysis Report ===")
    print(f"Risk Score : {result['risk_score']}")
    print(f"Risk Level : {result['risk_level']}")
    print("\nFindings:")

    if not result["findings"]:
        print("✔ No hallucination signals detected.")
        return

    for f in result["findings"]:
        print(
            f"- [{f['rule_id']}] "
            f"(sentence {f['sentence_index']}) "
            f"{f.get('sentence', '')}"
        )


if __name__ == "__main__":
    main()
