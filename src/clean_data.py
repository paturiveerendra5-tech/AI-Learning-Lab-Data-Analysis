from pathlib import Path
import os
from io import StringIO
from urllib.request import urlopen

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
DATA_PATH = DATA_DIR / "ai_learning_lab.csv"
OUTPUT_DIR = ROOT / "output"
OUTPUT_FILE = OUTPUT_DIR / "cleaned_ai_learning_lab.csv"


def load_dataset(path: Path) -> pd.DataFrame:
    if path.exists():
        return pd.read_csv(path)

    remote_url = os.getenv("AI_LEARNING_LAB_URL")
    if remote_url:
        with urlopen(remote_url) as response:
            content = response.read().decode("utf-8")
            return pd.read_csv(StringIO(content))

    raise FileNotFoundError(f"Dataset not found at {path}")


def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()
    cleaned.columns = [col.strip().lower().replace(" ", "_") for col in cleaned.columns]

    for column in ["student_id", "course"]:
        if column in cleaned.columns:
            cleaned[column] = cleaned[column].astype(str).str.strip()
            cleaned[column] = cleaned[column].replace({"nan": pd.NA, "None": pd.NA, "": pd.NA})

    numeric_columns = [
        "study_hours",
        "quiz_score",
        "assignment_score",
        "final_exam_score",
    ]
    for column in numeric_columns:
        if column in cleaned.columns:
            cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")
            median_value = cleaned[column].median()
            cleaned[column] = cleaned[column].fillna(median_value)

    for column in ["student_id", "course"]:
        if column in cleaned.columns:
            cleaned[column] = cleaned[column].fillna("Unknown")

    cleaned = cleaned.dropna(how="all")
    return cleaned


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    dataset = load_dataset(DATA_PATH)
    cleaned_dataset = clean_dataset(dataset)
    cleaned_dataset.to_csv(OUTPUT_FILE, index=False)
    print(f"Loaded {len(dataset)} rows and saved cleaned data to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
