# backend/metadata.py

def generate_metadata(filename, entities):

    metadata = {
        "filename": filename,
        "people": [],
        "dates": [],
        "organizations": []
    }

    for entity in entities:
        if entity["label"] == "PERSON":
            metadata["people"].append(entity["text"])
        elif entity["label"] == "DATE":
            metadata["dates"].append(entity["text"])
        elif entity["label"] == "ORG":
            metadata["organizations"].append(entity["text"])

    return metadata