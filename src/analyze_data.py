from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INPUT_FILE = ROOT / "output" / "cleaned_ai_learning_lab.csv"
OUTPUT_FILE = ROOT / "output" / "report.txt"


def main() -> None:
    df = pd.read_csv(INPUT_FILE)

    course_counts = df["course"].value_counts().sort_index()
    average_scores = {
        column: round(df[column].mean(), 2)
        for column in ["study_hours", "quiz_score", "assignment_score", "final_exam_score"]
        if column in df.columns
    }

    lines = [
        "AI Learning Lab Data Analysis Report",
        "==================================",
        f"Total records: {len(df)}",
        "",
        "Course distribution:",
    ]
    for course, count in course_counts.items():
        lines.append(f"- {course}: {count}")

    lines.extend([
        "",
        "Average scores:",
    ])
    for metric, value in average_scores.items():
        lines.append(f"- {metric.replace('_', ' ')}: {value}")

    OUTPUT_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Report saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
