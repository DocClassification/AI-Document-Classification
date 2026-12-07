# backend/legalbert.py

from transformers import AutoTokenizer, AutoModel
import torch

LEGALBERT_MODEL = "nlpaueb/legal-bert-base-uncased"

tokenizer = AutoTokenizer.from_pretrained(LEGALBERT_MODEL)
model = AutoModel.from_pretrained(LEGALBERT_MODEL)

def generate_embedding(text):

    inputs = tokenizer(text[:5000],
        return_tensors="pt",
        truncation=True,
        max_length=500,
        padding=True
    )

    with torch.no_grad():
        outputs = model(**inputs)

    embedding = outputs.last_hidden_state.mean(dim=1)

    return embedding