"""Grounded or not: check each answer sentence against a reference policy."""

import argparse
import re


STOP_WORDS = set("""
    a an the and or but of for in on at to by from with as
    is am are was were be been being do does did has have had
    it its this that these those
""".split())
NEGATIONS = {"not", "no", "never"}
NUMBER = re.compile(r"(?:(?<!\w)[+-])?\d+(?:,\d{3})*(?:\.\d+)?")


class Sentence:
    def __init__(self, text):
        self.text = text
        words = set(re.findall(r"[^\W\d_]+", text.casefold()))
        self.numbers = {n.replace(",", "") for n in NUMBER.findall(text)}
        self.negated = bool(words & NEGATIONS)
        self.terms = words - STOP_WORDS - NEGATIONS

    def match_key(self, source):
        """Rank wording first so a shared number cannot outweigh the topic."""
        return (
            len(self.terms & source.terms),
            len(self.numbers & source.numbers),
            self.negated == source.negated,
        )

    def verdict(self, source):
        # A refund deadline elsewhere in the policy cannot justify a return window.
        if self.numbers - source.numbers or self.negated != source.negated:
            return "not supported"
        overlap = len(self.terms & source.terms) / max(1, len(self.terms))
        if overlap >= 0.75:
            return "supported"
        if overlap >= 0.40:
            return "in between"
        return "not supported"


def sentences(text):
    return [Sentence(s) for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s]


def check(document, answer):
    """Return (claim, verdict, evidence) tuples in answer order."""
    sources = sentences(document)
    if not sources:
        raise ValueError("A reference sentence is required for evidence.")

    results = []
    for claim in sentences(answer):
        best = max(sources, key=claim.match_key)
        results.append((claim.text, claim.verdict(best), best.text))
    return results


def display(document, answer):
    for claim, verdict, evidence in check(document, answer):
        print(f"Claim: {claim}\nVerdict: {verdict}\nEvidence: {evidence}\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("document", help="Reference text")
    parser.add_argument("answer", help="AI answer text")
    args = parser.parse_args()
    if not args.document.strip() or not args.answer.strip():
        parser.error("Provide both a reference document and an answer.")
    display(args.document, args.answer)
