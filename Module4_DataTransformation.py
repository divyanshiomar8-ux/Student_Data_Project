import pandas as pd

df = pd.read_csv("output/cleaned_data.csv")
def grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 40:
        return "D"
    else:
        return "F"

df["Grade"] = df["Marks"].apply(grade)

print(df[["Marks", "Grade"]].head())
def result(marks):
    if marks >= 40:
        return "Pass"
    else:
        return "Fail"

df["Result"] = df["Marks"].apply(result)

print(df[["Marks", "Grade", "Result"]].head())
# Performance Score
df["PerformanceScore"] = (
    df["Marks"] * 0.6
    + df["Attendance"] * 0.3
    + df["StudyHours"] * 2
)

print("\nPerformance Score")
print(df[["Marks", "Attendance", "StudyHours", "PerformanceScore"]].head())
df.to_csv("output/transformed_data.csv", index=False)

print("\nTransformed data saved successfully!")