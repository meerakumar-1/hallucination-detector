# LLM Hallucination Detector (Rule-Based)

A rule-based static analysis tool that detects hallucination patterns in LLM-generated text.

## Features
- Date contradiction detection
- Internal logical contradictions
- Overconfidence without evidence
- Sentence-level localization
- Severity-weighted risk scoring
- CLI interface with JSON output

## Usage

```bash
python hallucination_check.py input.txt
python hallucination_check.py input.txt --json
python hallucination_check.py input.txt --threshold 0.7
