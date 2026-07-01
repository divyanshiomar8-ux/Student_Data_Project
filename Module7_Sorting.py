import pandas as pd

# Read transformed data
df = pd.read_csv("output/transformed_data.csv")

# Sort by Marks
print("Students Sorted by Marks")
print(df.sort_values(by="Marks", ascending=False))

# Sort by Attendance
print("\nStudents Sorted by Attendance")
print(df.sort_values(by="Attendance", ascending=False))

# Sort by Study Hours
print("\nStudents Sorted by Study Hours")
print(df.sort_values(by="StudyHours", ascending=False))