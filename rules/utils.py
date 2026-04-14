import re

def split_sentences(text):
    """
    Returns a list of (index, sentence) tuples
    """
    raw_sentences = re.split(r"[.!?]\s*", text)
    sentences = []

    for idx, s in enumerate(raw_sentences):
        s = s.strip()
        if s:
            sentences.append((idx, s))

    return sentences
