import pandas as pd

df = pd.read_csv("output/transformed_data.csv")
top_students = df[df["Grade"] == "A"]

top_students.to_csv("output/top_performing_students.csv", index=False)

print("Top-performing students saved")
failed_students = df[df["Result"] == "Fail"]

failed_students.to_csv("output/failed_students.csv", index=False)

print("Failed students saved")
low_attendance = df[df["Attendance"] < 75]

low_attendance.to_csv("output/low_attendance_students.csv", index=False)

print("Low attendance students saved")
study_more = df[df["StudyHours"] > 8]

study_more.to_csv("output/high_study_hours_students.csv", index=False)

print("High study hours students saved")