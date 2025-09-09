#!/usr/bin/env python
"""Day 1 — Matplotlib basics"""
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

data_path = Path("data") / "students.csv"
df = pd.read_csv(data_path)

# Bar chart: Names vs Marks
plt.figure()
plt.bar(df["Name"], df["Marks"])
plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Student Marks (Day 1)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("students_marks.png")
print("Saved bar chart to students_marks.png")
plt.show()