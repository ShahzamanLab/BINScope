import pandas as pd

def load_bins(uploaded_file):
    df = pd.read_csv(uploaded_file, dtype={"BIN": "string"})

    if "BIN" not in df.columns:
        raise ValueError("CSV must contain a BIN column.")

    df["BIN"] = df["BIN"].str.strip()

    df = df[df["BIN"].str.fullmatch(r"\d{6,8}", na=False)]

    return df.drop_duplicates(subset=["BIN"]).reset_index(drop=True)