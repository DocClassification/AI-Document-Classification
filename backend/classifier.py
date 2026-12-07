# backend/classifier.py

def classify_document(text):

    text = text.lower()

    if any(word in text for word in ["court", "justice", "judge", "motion", "respondent", "applicant"]):
        return "Court Decision"

    if any(word in text for word in ["agreement","party", "contract"]):
        return "Contract"

    if any(word in text for word in ["lease", "tenant", "landlord"]):
        return "Lease"

    return "Other"