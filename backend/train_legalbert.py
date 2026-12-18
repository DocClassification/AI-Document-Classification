# backend/train_legalbert.py

import argparse
import json
import random
import re
from pathlib import Path
import torch
from datasets import Dataset
from huggingface_hub import hf_hub_download
from transformers import (
    AutoTokenizer,
    AutoModelForQuestionAnswering,
    TrainingArguments,
    Trainer,
    DefaultDataCollator,
)

BASE_MODEL = "nlpaueb/legal-bert-base-uncased"
DATASET_REPO = "theatticusproject/cuad"
DATASET_FILE = "CUAD_v1/CUAD_v1.json"
BACKEND_DIR = Path(__file__).resolve().parent
MODEL_OUTPUT_DIR = (BACKEND_DIR / "models" / "legalbert_cuad")
MAX_LENGTH = 384
DOC_STRIDE = 128
SEED = 42

def download_dataset():
    print("Downloading CUAD dataset...")
    file_path = hf_hub_download(repo_id=DATASET_REPO, filename=DATASET_FILE, repo_type="dataset",)
    print("Dataset downloaded successfully.")
    return file_path

def extract_category(question):

    match = re.search(r'related to\s+"([^"]+)"', question, flags=re.IGNORECASE,)
    if match:
        return match.group(1).strip()
    return None

def load_cuad_examples(file_path):
    print("Reading CUAD annotations...")
    with open(file_path, "r", encoding="utf-8") as file:
        raw_data = json.load(file)
    examples = []
    category_questions = {}

    for document in raw_data["data"]:
        title = document.get("title", "")
        for paragraph in document["paragraphs"]:
            context = paragraph["context"]
            for qa in paragraph["qas"]:
                question = qa["question"]
                category = extract_category(question)
                if category:
                    category_questions.setdefault(category, question,)
                answers = qa.get("answers", [])
                answer_texts = [answer["text"] for answer in answers]
                answer_starts = [answer["answer_start"]for answer in answers]
                examples.append({
                    "id": qa["id"],
                    "title": title,
                    "context": context,
                    "question": question,
                    "answers": {"text": answer_texts, "answer_start": answer_starts,},
                })

    print(f"Loaded {len(examples)} question-answer examples.")
    print( f"Found {len(category_questions)} clause categories.")
    return examples, category_questions

def split_by_contract(examples):
    random_generator = random.Random(SEED)

    titles = sorted({
        example["title"]
        for example in examples})

    random_generator.shuffle(titles)
    split_index = max(1, int(len(titles) * 0.9),)
    train_titles = set(titles[:split_index])
    validation_titles = set(titles[split_index:])

    train_examples = [
        example
        for example in examples
        if example["title"] in train_titles
    ]

    validation_examples = [
        example
        for example in examples
        if example["title"] in validation_titles
    ]

    print(f"Training examples: {len(train_examples)}")
    print(f"Validation examples: {len(validation_examples)}")
    return Dataset.from_list(train_examples), Dataset.from_list(validation_examples),

def tokenize_examples(examples, tokenizer):

    tokenized = tokenizer(
        [
            question.strip()
            for question in examples["question"]
        ],
        examples["context"],
        truncation="only_second",
        max_length=MAX_LENGTH,
        stride=DOC_STRIDE,
        return_overflowing_tokens=True,
        return_offsets_mapping=True,
        padding="max_length",
    )

    sample_mapping = tokenized.pop("overflow_to_sample_mapping")
    offset_mapping = tokenized.pop("offset_mapping")

    start_positions = []
    end_positions = []

    for i, offsets in enumerate(offset_mapping):
        input_ids = tokenized["input_ids"][i]

        cls_index = input_ids.index(tokenizer.cls_token_id)

        sequence_ids = tokenized.sequence_ids(i)
        sample_index = sample_mapping[i]
        answers = examples["answers"][sample_index]

        context_token_indices = [
            index
            for index, sequence_id
            in enumerate(sequence_ids)
            if sequence_id == 1
        ]

        if not context_token_indices:
            start_positions.append(cls_index)
            end_positions.append(cls_index)
            continue

        context_start = context_token_indices[0]
        context_end = context_token_indices[-1]
        matched_span = None

        for answer_text, answer_start in zip(answers["text"], answers["answer_start"],):
            answer_end = (answer_start + len(answer_text))

            if offsets[context_start][0] <= answer_start and offsets[context_end][1] >= answer_end:
                matched_span = (answer_start, answer_end,)
                break

        if matched_span is None:
            start_positions.append(cls_index)
            end_positions.append(cls_index)
            continue

        answer_start, answer_end = matched_span
        token_start = context_start

        while token_start <= context_end and offsets[token_start][0] <= answer_start:
            token_start += 1
        token_start -= 1
        token_end = context_end

        while token_end >= context_start and offsets[token_end][1] >= answer_end:
            token_end -= 1
        token_end += 1
        start_positions.append(token_start)
        end_positions.append(token_end)
    tokenized["start_positions"] = start_positions
    tokenized["end_positions"] = end_positions

    return tokenized

def train_model(max_examples=None, epochs=2):

    print("Starting LegalBERT fine-tuning...")
    dataset_path = download_dataset()
    examples, category_questions = (load_cuad_examples(dataset_path))
    train_dataset, validation_dataset = (split_by_contract(examples))

    if max_examples is not None:
        train_dataset = train_dataset.shuffle(seed=SEED)
        train_dataset = train_dataset.select(
            range(min(max_examples,len(train_dataset),))
        )
        validation_dataset = validation_dataset.shuffle(seed=SEED)
        validation_dataset = validation_dataset.select(
            range(min(max(1, max_examples // 10), len(validation_dataset)))
        )

    tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL,use_fast=True,)
    model = (AutoModelForQuestionAnswering.from_pretrained(BASE_MODEL))
    print("Tokenizing training examples...")

    train_tokenized = train_dataset.map(
        lambda batch: tokenize_examples( batch, tokenizer,),
        batched=True,
        batch_size=8,
        remove_columns=train_dataset.column_names,
    )
    print("Checking positive and negative windows")
    cls_token_id = tokenizer.cls_token_id

    def is_positive_clause_window(example):
        input_ids = example["input_ids"]
        cls_index = input_ids.index(cls_token_id)
        return (example["start_positions"] != cls_index or example["end_positions"] != cls_index)

    positive_windows = train_tokenized.filter(is_positive_clause_window)
    negative_windows = train_tokenized.filter(lambda example: not is_positive_clause_window(example))

    print("Positive clause windows:",len(positive_windows))
    print("Negative clause windows:",len(negative_windows))
    if len(positive_windows) > 0:
        negative_windows = negative_windows.shuffle(seed=SEED)
        negative_windows = negative_windows.select(
            range(
                min(len(negative_windows), len(positive_windows))
            )
        )

        from datasets import concatenate_datasets
        train_tokenized = concatenate_datasets([positive_windows, negative_windows,])
        train_tokenized = train_tokenized.shuffle( seed=SEED)
        print("Balanced training windows:",len(train_tokenized))
    else:
        raise ValueError("No positive clause examples were found. Check CUAD annotation preprocessing.")

    print("Tokenizing validation examples")
    validation_tokenized = validation_dataset.map(
        lambda batch: tokenize_examples(batch, tokenizer,),
        batched=True,
        batch_size=8,
        remove_columns=validation_dataset.column_names,
    )

    MODEL_OUTPUT_DIR.mkdir(parents=True, exist_ok=True,)

    training_args = TrainingArguments(
        output_dir=str(MODEL_OUTPUT_DIR),
        eval_strategy="epoch",
        save_strategy="epoch",
        learning_rate=2e-5,
        per_device_train_batch_size=2,
        per_device_eval_batch_size=2,
        gradient_accumulation_steps=4,
        num_train_epochs=epochs,
        weight_decay=0.01,
        logging_steps=50,
        save_total_limit=2,
        fp16=torch.cuda.is_available(),
        seed=SEED,
        report_to="none",
    )

    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_tokenized,
        eval_dataset=validation_tokenized,
        processing_class=tokenizer,
        data_collator=DefaultDataCollator(),
    )

    print("Training model...")
    trainer.train()
    print("Evaluating model...")
    metrics = trainer.evaluate()
    print("Evaluation metrics:")
    print(metrics)
    print("Saving model...")
    trainer.save_model( str(MODEL_OUTPUT_DIR))
    tokenizer.save_pretrained(str(MODEL_OUTPUT_DIR))
    questions_path = (MODEL_OUTPUT_DIR / "clause_questions.json")

    with open(questions_path, "w", encoding="utf-8",) as file:
        json.dump(category_questions, file, indent=2, ensure_ascii=False,)

    print("LegalBERT training complete!")
    print(f"Model saved to: {MODEL_OUTPUT_DIR}" )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-examples", type=int, default=None, help="Limit examples for a small test run.",)
    parser.add_argument("--epochs",type=int, default=2,)
    args = parser.parse_args()

    if (args.max_examples is not None and args.max_examples < 1):
        parser.error( "--max-examples must be positive")

    if args.epochs < 1:
        parser.error( "--epochs must be positive")

    train_model(max_examples=args.max_examples,epochs=args.epochs,)
