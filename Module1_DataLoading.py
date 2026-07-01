import pandas as pd

df = pd.read_csv("data/student_dataset_v2.csv", sep=r"\s+")

print("First Five Records")
print(df.head())

print("\nLast Five Records")
print(df.tail())

print("\nShape")
print(df.shape)

print("\nColumn Names")
print(df.columns)

print("\nData Types")
print(df.dtypes)