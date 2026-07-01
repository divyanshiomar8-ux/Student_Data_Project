import pandas as pd

# Read transformed data
df = pd.read_csv("output/transformed_data.csv")

# Create Report
report = {
    "Total Students": [len(df)],
    "Passed Students": [len(df[df["Result"] == "Pass"])],
    "Failed Students": [len(df[df["Result"] == "Fail"])],
    "Highest Marks": [df["Marks"].max()],
    "Lowest Marks": [df["Marks"].min()],
    "Average Marks": [df["Marks"].mean()],
    "Average Attendance": [df["Attendance"].mean()],
    "Grade Distribution": [df["Grade"].value_counts().to_dict()]
}

# Convert report into DataFrame
report_df = pd.DataFrame(report)

# Save report
report_df.to_csv("output/report.csv", index=False)

print("Report Generated Successfully!")
print(report_df)