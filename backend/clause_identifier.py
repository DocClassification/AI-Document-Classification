# backend/clause_identifier.py

import json
from pathlib import Path
from transformers import pipeline
BACKEND_DIR = Path(__file__).resolve().parent
MODEL_PATH = BACKEND_DIR / "models" / "legalbert_cuad"
QUESTIONS_PATH = MODEL_PATH / "clause_questions.json"
MINIMUM_SCORE = 0.35
MAX_ANALYSIS_CHARACTERS = 60000

qa_pipeline = None
clause_questions = None

def load_clause_model():
    global qa_pipeline
    global clause_questions
    if qa_pipeline is not None:
        return
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Fine-tuned LegalBERT model not found. "
            "Run train_legalbert.py first."
        )

    if not QUESTIONS_PATH.exists():
        raise FileNotFoundError("Clause questions file not found.")

    print("Loading fine-tuned LegalBERT...")

    qa_pipeline = pipeline(task="question-answering", model=str(MODEL_PATH), tokenizer=str(MODEL_PATH),)
    with open(QUESTIONS_PATH,"r",encoding="utf-8",) as file:
        clause_questions = json.load(file)
    print("Clause identification model loaded.")

def identify_clauses(text):
    if not text or not text.strip():
        return {"clauses": [],"analyzed_characters": 0,"truncated": False,}

    load_clause_model()
    analyzed_text = text[:MAX_ANALYSIS_CHARACTERS]
    results = []

    for category, question in (clause_questions.items()):
        try:
            prediction = qa_pipeline(
                question=question,
                context=analyzed_text,
                handle_impossible_answer=True,
                max_seq_len=384,
                doc_stride=128,
                max_answer_len=200,
            )
            answer = prediction.get("answer", "",).strip()

            score = float(prediction.get("score", 0.0,))

            if answer and score >= MINIMUM_SCORE:
                results.append({"category": category, "text": answer,"score": round(score, 4),})

        except Exception as error:
            print(f"Error identifying {category}: {error}")
    results.sort(key=lambda item: item["score"], reverse=True,)

    return {
        "clauses": results,
        "analyzed_characters": len(analyzed_text),
        "truncated": (len(text) > len(analyzed_text)),
    }