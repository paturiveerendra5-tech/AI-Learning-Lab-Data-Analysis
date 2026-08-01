from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INPUT_FILE = ROOT / "output" / "cleaned_ai_learning_lab.csv"
OUTPUT_DIR = ROOT / "output"


def main() -> None:
    df = pd.read_csv(INPUT_FILE)
    OUTPUT_DIR.mkdir(exist_ok=True)

    course_counts = df["course"].value_counts()
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(course_counts.index, course_counts.values, color="#4C78A8")
    ax.set_title("Course Distribution")
    ax.set_xlabel("Course")
    ax.set_ylabel("Count")
    plt.xticks(rotation=20)
    plt.tight_layout()
    fig.savefig(OUTPUT_DIR / "course_distribution.png")
    plt.close(fig)

    if "final_exam_score" in df.columns:
        fig, ax = plt.subplots(figsize=(8, 5))
        ax.hist(df["final_exam_score"], bins=8, color="#F58518", edgecolor="black")
        ax.set_title("Final Exam Score Distribution")
        ax.set_xlabel("Final Exam Score")
        ax.set_ylabel("Frequency")
        plt.tight_layout()
        fig.savefig(OUTPUT_DIR / "score_distribution.png")
        plt.close(fig)

    print("Charts saved to output directory")


if __name__ == "__main__":
    main()
