import pandas as pd

df = pd.read_csv("data/student_dataset_v2.csv", sep=r"\s+")
print("Missing Values")
print(df.isnull().sum())
print("\nDuplicate Records")
print(df.duplicated().sum())
print("\nDescriptive Statistics")
print(df.describe())
print("\nSummary Information")
df.info()
print("\nMemory Usage")
print(df.memory_usage())
print("\nSummary Information")
df.info()

print("\nMemory Usage")
print(df.memory_usage())