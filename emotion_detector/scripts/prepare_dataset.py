# scripts/prepare_dataset.py
"""
Walks the datasets under data/ and produces artifacts/features.csv
Assumes file naming or folder structure includes emotion label.
You may need to implement `get_label_from_path()` to parse labels per dataset.
"""

import os
import pandas as pd
import numpy as np
from extract_features import extract_features_file

# Simple example parser for RAVDESS-like filenames; adapt for each dataset.
def get_label_from_filename(filename):
    # Modify this mapping according to all datasets you use
    # Example for RAVDESS: '03-01-05-02-02-01-12.wav' -> emotion index 05 -> maybe 'sad'
    # Simpler: rely on parent folder name as label if datasets are organized that way
    return None

def prepare_from_root(root_dir="data", out_csv="artifacts/features.csv"):
    rows = []
    for root, _, files in os.walk(root_dir):
        for f in files:
            if not f.lower().endswith(".wav"):
                continue
            full = os.path.join(root, f)
            # Try to infer label by parent folder name (common layout: data/dataset/emotion/*.wav)
            parent = os.path.basename(os.path.dirname(full))
            label = parent.lower()
            # if parser needed, try filename parser
            inferred = get_label_from_filename(f)
            if inferred:
                label = inferred
            try:
                feat = extract_features_file(full)
                rows.append(np.hstack([feat, label]))
            except Exception as e:
                print(f"Failed {full}: {e}")

    # Build DataFrame
    # Determine feature length by first row
    if not rows:
        raise RuntimeError("No audio files found. Check data/ path.")
    feat_len = len(rows[0]) - 1
    cols = [f"f{i}" for i in range(feat_len)] + ["label"]
    df = pd.DataFrame(rows, columns=cols)
    # Ensure label is last column and proper dtype
    df['label'] = df['label'].astype(str)
    os.makedirs(os.path.dirname(out_csv), exist_ok=True)
    df.to_csv(out_csv, index=False)
    print("Saved features to", out_csv)

if __name__ == "__main__":
    prepare_from_root()
