# Task 2: Exploratory Data Analysis (EDA)
# Dataset: Student Performance (practice dataset)

import pandas as pd

df = pd.read_csv("student_performance.csv")

print("FIRST 5 ROWS")
print(df.head())

print("\nDATASET SHAPE (rows, columns)")
print(df.shape)

print("\nCOLUMN NAMES")
print(df.columns.tolist())

print("\nDATA TYPES")
print(df.dtypes)

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nSUMMARY STATISTICS")
print(df.describe())

print("\nPASS / NEEDS IMPROVEMENT COUNT")
print(df["Result"].value_counts())

print("\nAVERAGE FINAL SCORE")
print(round(df["Final_Score"].mean(), 2))

print("\nAVERAGE STUDY HOURS")
print(round(df["Study_Hours"].mean(), 2))

print("\nCORRELATION: STUDY HOURS AND FINAL SCORE")
print(round(df["Study_Hours"].corr(df["Final_Score"]), 2))

# Save a small text report
with open("eda_report.txt", "w", encoding="utf-8") as f:
    f.write("STUDENT PERFORMANCE - EDA REPORT\n")
    f.write(f"Rows and columns: {df.shape}\n")
    f.write(f"Average final score: {df['Final_Score'].mean():.2f}\n")
    f.write(f"Average study hours: {df['Study_Hours'].mean():.2f}\n")
    f.write(f"Pass counts:\n{df['Result'].value_counts().to_string()}\n")
    f.write(f"Study hours/final score correlation: {df['Study_Hours'].corr(df['Final_Score']):.2f}\n")

print("\nEDA completed. Check eda_report.txt")
