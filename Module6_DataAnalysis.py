import pandas as pd

df = pd.read_csv("output/transformed_data.csv")

print("Average Marks")
print(df["Marks"].mean())

print("\nHighest Marks")
print(df["Marks"].max())

print("\nLowest Marks")
print(df["Marks"].min())

print("\nAverage Attendance")
print(df["Attendance"].mean())

print("\nAverage Study Hours")
print(df["StudyHours"].mean())

print("\nPass Percentage")
pass_percent = (df["Result"] == "Pass").mean() * 100
print(pass_percent)

print("\nFail Percentage")
fail_percent = (df["Result"] == "Fail").mean() * 100
print(fail_percent)

print("\nGrade Distribution")
print(df["Grade"].value_counts())