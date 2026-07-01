import pandas as pd

df = pd.read_csv("data/student_dataset_v2.csv", delim_whitespace=True)
print("Duplicate Records Before:")
print(df.duplicated().sum())

df = df.drop_duplicates()

print("\nDuplicate Records After:")
print(df.duplicated().sum())
print("\nMissing Values Before:")
print(df.isnull().sum())

# Fill missing values in Marks column with mean
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

print("\nMissing Values After:")
print(df.isnull().sum())
# Remove invalid attendance
df = df[(df["Attendance"] >= 0) & (df["Attendance"] <= 100)]

# Remove invalid study hours
df = df[df["StudyHours"] >= 0]

# Remove invalid marks
df = df[(df["Marks"] >= 0) & (df["Marks"] <= 100)]

print("\nData after removing invalid entries:")
print(df.shape)
df.to_csv("output/cleaned_data.csv", index=False)

print("\nCleaned data saved successfully!")