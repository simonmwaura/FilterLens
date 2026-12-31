import ast
import html
import re
import sys
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "backend"))
from app.services.anonymizer import anonymize

LABELS = {"normal": "neutral", "abuse": "offensive", "abusive": "offensive",
          "hate": "hate_speech"}


def load_kaggle():
    df = pd.read_csv(ROOT / "raw" / "kaggle.zip")
    # 0 = neither, 1 = offensive, 2 = hate (matches the vote columns)
    label = df["Class"].map({0: "neutral", 1: "offensive", 2: "hate_speech"})
    return pd.DataFrame({"text": df["Tweet"], "label": label, "source": "kaggle"})


def load_afrihate():
    from datasets import load_dataset
    data = load_dataset("afrihate/afrihate", "swa")  # swa = Swahili
    df = pd.concat([split.to_pandas() for split in data.values()])
    text = df["tweet"] if "tweet" in df else df["text"]
    label = df["label"].str.strip().str.lower().map(LABELS)
    return pd.DataFrame({"text": text, "label": label, "source": "afrihate"})


def clean(text):
    text = str(text).strip()
    if text.startswith("["):  # Kaggle tweets look like ['the tweet']
        try:
            text = " ".join(ast.literal_eval(text))
        except (ValueError, SyntaxError):
            text = text.strip("[]'\"")
    text = html.unescape(text)
    text = re.sub(r"USERNAME_\d+", "@user", text)
    text = re.sub(r"pic\.twitter\.com/\S+", "<url>", text)
    text = re.sub(r"\bRT\b\s*(@user\s*:?\s*)?", "", text)
    return re.sub(r"\s+", " ", anonymize(text)).strip()


frames = [load_kaggle()]
if "--kaggle-only" not in sys.argv:
    frames.append(load_afrihate())
df = pd.concat(frames, ignore_index=True)
print("Loaded:", len(df))

df = df.dropna()
df["text"] = df["text"].map(clean)
words = df["text"].str.replace(r"@user|<\w+>", "", regex=True).str.count(r"\w+")
df = df[words >= 2]
key = df["text"].str.lower()
df = df[df.groupby(key)["label"].transform("nunique") == 1]  # conflicting labels
df = df[~df["text"].str.lower().duplicated()]

train, rest = train_test_split(df, test_size=0.2, stratify=df["label"], random_state=42)
val, test = train_test_split(rest, test_size=0.5, stratify=rest["label"], random_state=42)
out = ROOT / "processed"
out.mkdir(exist_ok=True)
for name, part in [("train", train), ("val", val), ("test", test)]:
    part.to_csv(out / f"{name}.csv", index=False)

print("Kept:", len(df))
print(pd.crosstab(df["source"], df["label"], margins=True))
