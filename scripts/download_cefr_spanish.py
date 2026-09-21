from datasets import load_dataset
import os

print("Downloading Spanish CEFR dataset...")

dataset = load_dataset("UniversalCEFR/hablacultura_es")

df = dataset["train"].to_pandas()

os.makedirs("datasets", exist_ok=True)

df.to_csv("datasets/cefr_spanish.csv", index=False)

print("Download completed!")
print("Rows:", len(df))
print("Saved to: datasets/cefr_spanish.csv")