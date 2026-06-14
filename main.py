"""
AI Data Cleaner - Clean and normalize messy datasets.
"""
import pandas as pd
import re

class DataCleaner:
    def __init__(self):
        self.df = None

    def load_csv(self, path: str):
        self.df = pd.read_csv(path)
        print(f"Loaded {len(self.df)} rows, {len(self.df.columns)} cols")
        return self

    def drop_duplicates(self):
        before = len(self.df)
        self.df = self.df.drop_duplicates()
        print(f"Removed {before - len(self.df)} duplicates")

    def fill_missing(self, strategy: str = "mean"):
        for col in self.df.columns:
            if self.df[col].dtype in ("int64","float64"):
                self.df[col] = self.df[col].fillna(self.df[col].mean() if strategy == "mean" else self.df[col].median())
            else:
                self.df[col] = self.df[col].fillna("N/A")

    def normalize_text(self, col: str):
        if col in self.df.columns:
            self.df[col] = self.df[col].astype(str).str.lower().str.strip()
            self.df[col] = self.df[col].apply(lambda x: re.sub(r"[^a-z0-9\s]", "", x))

    def export(self, path: str = "cleaned.csv"):
        self.df.to_csv(path, index=False)
        print(f"Exported: {path}")

if __name__ == "__main__":
    DataCleaner().load_csv("data.csv").drop_duplicates().fill_missing().export()
