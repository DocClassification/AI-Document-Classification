from pathlib import Path
import json

from transformers import pipeline


MODEL_PATH = (
    Path(__file__).resolve().parent
    / "models"
    / "legalbert_cuad"
)

qa = pipeline(
    "question-answering",
    model=str(MODEL_PATH),
    tokenizer=str(MODEL_PATH),
)

with open(
    MODEL_PATH / "clause_questions.json",
    "r",
    encoding="utf-8",
) as file:

    questions = json.load(file)

text = """
This Services Agreement is entered into between
ABC Corporation and XYZ Limited.

This Agreement shall be governed by and
construed in accordance with the laws of Ontario.

Either party may terminate this Agreement
upon thirty days written notice.
"""

categories = [
    "Governing Law",
    "Termination For Convenience",
    "Parties",
]


for category in categories:
    print("\n" + "=" * 50)
    print("CATEGORY:", category)
    question = questions[category]
    print("\nTEST 1: Allow no-answer prediction")
    result1 = qa(
        question=question,
        context=text,
        handle_impossible_answer=True,
    )

    print(result1)

    print("\nTEST 2: Force an answer prediction")

    result2 = qa(
        question=question,
        context=text,
        handle_impossible_answer=False,
    )
    print(result2)