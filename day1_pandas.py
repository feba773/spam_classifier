#!/usr/bin/env python
"""Day 1 — Pandas basics"""
import pandas as pd
from pathlib import Path

data_path = Path("data") / "students.csv"
df = pd.read_csv(data_path)

print("Data loaded from", data_path)
print(df.head(), "\n")

print("Basic info:")
print(df.info())
print("\nDescribe:")
print(df.describe(include='all'), "\n")

# Average marks
avg = df["Marks"].mean()
print(f"Average marks: {avg:.2f}")

# Top 3 students
top3 = df.sort_values(by="Marks", ascending=False).head(3)
print("\nTop 3 students by marks:")
print(top3)

# Save the top 3 list
out_path = Path("data") / "top3.csv"
top3.to_csv(out_path, index=False)
print("\nSaved top 3 to", out_path)