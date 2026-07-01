import pandas as pd

# Load transformed dataset
df = pd.read_csv("output/transformed_data.csv")

# Mean
print("Mean")
print(df[["Marks", "Attendance", "StudyHours"]].mean())

# Median
print("\nMedian")
print(df[["Marks", "Attendance", "StudyHours"]].median())

# Mode
print("\nMode")
print(df[["Marks", "Attendance", "StudyHours"]].mode())

# Standard Deviation
print("\nStandard Deviation")
print(df[["Marks", "Attendance", "StudyHours"]].std())

# Variance
print("\nVariance")
print(df[["Marks", "Attendance", "StudyHours"]].var())

# Correlation Matrix
print("\nCorrelation Matrix")
print(df[["Marks", "Attendance", "StudyHours"]].corr())