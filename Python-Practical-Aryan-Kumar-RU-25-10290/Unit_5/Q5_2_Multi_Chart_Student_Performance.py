# Name: Aryan Kumar
# Roll Number: RU-25-10290
# Unit: 5
# Question Number: 5.2
# Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path(__file__).resolve().parent

def grade(percentage):
    if percentage >= 90: return "A"
    if percentage >= 80: return "B"
    if percentage >= 70: return "C"
    if percentage >= 60: return "D"
    return "F"

def main():
    data = {
        "Student": [f"Student {i:02d}" for i in range(1, 26)],
        "Python": [88, 76, 92, 65, 81, 59, 95, 72, 84, 90, 63, 79, 87, 74, 68, 91, 83, 77, 96, 61, 85, 73, 89, 80, 94],
        "Mathematics": [82, 71, 89, 68, 77, 55, 93, 75, 86, 88, 66, 80, 84, 70, 64, 95, 79, 74, 91, 62, 87, 72, 85, 78, 90],
        "Statistics": [85, 79, 94, 70, 83, 60, 91, 78, 88, 86, 69, 82, 90, 73, 66, 93, 81, 76, 95, 65, 89, 75, 87, 80, 92],
        "DBMS": [90, 74, 88, 63, 79, 58, 96, 71, 82, 92, 67, 77, 85, 72, 61, 94, 80, 75, 93, 64, 86, 70, 84, 78, 91],
        "AI_ML": [87, 78, 91, 66, 85, 62, 94, 76, 89, 90, 70, 83, 88, 75, 68, 96, 82, 79, 92, 67, 90, 74, 86, 81, 95],
    }
    df = pd.DataFrame(data)
    subjects = ["Python", "Mathematics", "Statistics", "DBMS", "AI_ML"]
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / len(subjects)
    df["Grade"] = df["Percentage"].apply(grade)

    averages = df[subjects].mean()
    print("--- SUBJECT AVERAGES ---")
    print(averages.round(2))
    print("\n--- STUDENT RESULTS ---")
    print(df[["Student", "Total", "Percentage", "Grade"]].to_string(index=False))
    df.to_csv(BASE / "student_performance.csv", index=False)

    # (a) Grouped/colored bar chart comparing subject averages.
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(subjects, averages.values, label="Average marks")
    ax.bar_label(bars, fmt="%.1f", padding=3)
    ax.set_title("Average Marks per Subject")
    ax.set_ylabel("Average marks (out of 100)")
    ax.set_ylim(0, 110)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig(BASE / "subject_average_bar.png", dpi=300)
    plt.close(fig)

    # (b) Pie chart for grade distribution, with largest slice exploded.
    distribution = df["Grade"].value_counts().sort_index()
    explode = [0.10 if value == distribution.max() else 0 for value in distribution.values]
    fig, ax = plt.subplots(figsize=(7, 6))
    ax.pie(distribution.values, labels=distribution.index, autopct="%1.1f%%",
           startangle=90, explode=explode)
    ax.set_title("Student Grade Distribution")
    ax.legend(distribution.index, title="Grades", loc="best")
    fig.tight_layout()
    fig.savefig(BASE / "grade_distribution_pie.png", dpi=300)
    plt.close(fig)

    # (c) Histogram of overall student percentages.
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
    ax.set_title("Distribution of Overall Percentages")
    ax.set_xlabel("Overall percentage")
    ax.set_ylabel("Number of students")
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig(BASE / "overall_percentage_histogram.png", dpi=300)
    plt.close(fig)

    print("\nSaved three high-resolution charts (300 DPI) and student_performance.csv.")

if __name__ == "__main__":
    main()
