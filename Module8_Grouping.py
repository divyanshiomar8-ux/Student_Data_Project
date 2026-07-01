import pandas as pd

# Read transformed data
df = pd.read_csv("output/transformed_data.csv")

# Average Marks by Grade
print("Average Marks by Grade")
print(df.groupby("Grade")["Marks"].mean())

# Number of Students in Each Grade
print("\nNumber of Students in Each Grade")
print(df.groupby("Grade")["Grade"].count())

# Average Attendance by Grade
print("\nAverage Attendance by Grade")
print(df.groupby("Grade")["Attendance"].mean())