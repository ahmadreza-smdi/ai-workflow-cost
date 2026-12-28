"""Read the fixed local BANKING77 CSVs and train the two routing models."""
from collections import Counter, defaultdict
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import re



ROOT = Path(__file__).resolve().parent


def read_fixed(folder):
    spec = json.loads((ROOT / "sources.json").read_bytes())
    pieces = {}
    for item in spec["items"]:
        name = item["name"]
        if name not in ("train.csv", "test.csv"):
            raise ValueError("Unexpected filename")
        raw = (folder / name).read_bytes()
        if hashlib.sha256(raw).hexdigest() != item["sha256"]:
            raise ValueError(f"{name} does not match the saved version")
        reader = csv.DictReader(io.StringIO(raw.decode("utf-8"), newline=""))
        pieces[name] = [(tuple(re.findall("[a-z0-9]+", row["text"].lower())), row["category"])
                        for row in reader]
    return pieces["train.csv"], pieces["test.csv"]


def classify(train, inputs, paired):
    def features(words):
        return words + tuple(zip(words, words[1:])) if paired else words
    counts = defaultdict(Counter)
    for words, label in train:
        counts[label].update(features(words))
    vocab = set().union(*counts.values())
    norms = {label: len(vocab)+sum(c.values()) for label, c in counts.items()}
    ranked = []
    for words in inputs:
        row = tuple(f for f in features(words) if f in vocab)
        scores = []
        for label, c in counts.items():
            score = math.fsum(math.log((c[f]+1)/norms[label]) for f in row)
            scores.append((-round(score, 10), label))
        scores.sort()
        ranked.append((scores[0][1], round(scores[1][0]-scores[0][0], 10)))
    return ranked
