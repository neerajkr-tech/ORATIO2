from datasets import load_dataset
import os

print("Downloading UniversalCEFR dataset...")

dataset = load_dataset("UniversalCEFR/cefr_sp_en")

df = dataset["train"].to_pandas()

os.makedirs("datasets", exist_ok=True)

df.to_csv("datasets/cefr_english.csv", index=False)

print("Download completed!")
print("Rows:", len(df))
print("Saved to: datasets/cefr_english.csv")