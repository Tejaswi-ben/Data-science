import pandas as pd

# Reading a tab-delimited text file
df = pd.read_csv("students.txt", sep="\t")

print("Student Data:")
print(df)