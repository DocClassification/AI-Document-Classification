import os
os.environ["HF_HOME"] = "C:\\hf_cache"

from pathlib import Path
import pandas as pd
from datasets import load_dataset

# 1. Load the dataset
dataset = load_dataset("theatticusproject/cuad", revision="refs/convert/parquet", split="train")

# 2. Extract text from each PDF into a list called contracts_text
# (Using [:20] to test the first 20 contracts quickly; remove [:20] when ready for all 511)
contracts_text = []
for i, row in enumerate(dataset.select(range(20))):
    pdf_obj = row["pdf"]
    text = "\n".join(page.extract_text() or "" for page in pdf_obj.pages)
    contracts_text.append(text)
    print(f"Extracted contract {i + 1}/20")

# 3. Put the list into a DataFrame
df = pd.DataFrame({
    "contract_id": range(len(contracts_text)),
    "text": contracts_text
})

# 4. Save to CSV in the same folder as humanclassifier.py
output_path = Path(__file__).parent / "cuad_contracts.csv"
df.to_csv(output_path, index=False)

print(f"\nSaved {len(df)} contracts to: {output_path}")
print(df.head())


base_dir = Path(__file__).parent
input_csv = base_dir / "cuad_contracts.csv"
output_csv = base_dir / "cuad_labeled.csv"

# 1. Load your progress if cuad_labeled.csv already exists; otherwise start from cuad_contracts.csv
if output_csv.exists():
    df = pd.read_csv(output_csv)
else:
    df = pd.read_csv(input_csv)
    df["label"] = None  # Add an empty column for your manual labels

# 2. Define your categories (edit these to match your project's labels)
categories = {
    "1": "Affiliate Agreement",
    "2": "License Agreement",
    "3": "Service / Consulting",
    "4": "NDA / Confidentiality",
    "5": "Other"
}

print("=== Manual Contract Classifier ===")
print("Categories:", categories)
print("Type a number (1-5), or type 'q' to quit and save progress.\n")

# 3. Loop through only the unlabeled rows
for idx, row in df[df["label"].isna()].iterrows():
    print("=" * 60)
    print(f"Contract ID: {row['contract_id']} ({idx + 1} of {len(df)})")
    print("-" * 60)
    # Show the first 800 characters (usually contains the contract title & parties)
    print(str(row["text"])[:800])
    print("-" * 60)
    
    while True:
        choice = input("Enter category number (1-5) or 'q' to quit: ").strip().lower()
        if choice == "q":
            print(f"\nProgress saved to {output_csv}. Exiting.")
            exit()
        elif choice in categories:
            df.at[idx, "label"] = categories[choice]
            # Save immediately after every label so you never lose work
            df.to_csv(output_csv, index=False)
            print(f"-> Labeled as: {categories[choice]}\n")
            break
        else:
            print("Invalid input. Please enter 1-5 or 'q'.")

print(f"\nAll {len(df)} contracts are labeled! Saved to {output_csv}.")
