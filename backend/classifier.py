# backend/classifier.py
import re
DOCUMENT_PATTERNS = {
    "Lease": [
        r"\blease agreement\b",
        r"\blandlord\b",
        r"\btenant\b",
        r"\bpremises\b",
        r"\bmonthly rent\b",
    ],
    "Court Decision": [
        r"\bcourt of appeal\b",
        r"\bsupreme court\b",
        r"\bjudgment\b",
        r"\bthe court finds\b",
        r"\bthe appeal is dismissed\b",
        r"\bthe appeal is allowed\b",
    ],
    "Contract": [
        r"\bservice agreement\b",
        r"\bcontract\b",
        r"\bagreement between\b",
        r"\bterms and conditions\b",
        r"\bparties agree\b",
        r"\bthis agreement is made\b",
    ],
}

def classify_document(text):
    if not text or not text.strip():
        return "Other"

    text = text.lower()
    scores = {}

    for document_type, patterns in DOCUMENT_PATTERNS.items():
        score = 0
        for pattern in patterns:
            if re.search(pattern, text):
                score += 1
        scores[document_type] = score
    maximum_score = max(scores.values())

    if maximum_score == 0:
        return "Other"

    document_type = max(scores, key=scores.get)
    return document_type