import pandas as pd

df = pd.read_csv("students.csv")

print("Original Data:")
print(df)

df = df.dropna()

for col in ["Math", "English", "Science"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

averages = df[["Math", "English", "Science"]].mean()

print("\nAverage Marks of the Class:")
print(averages)
