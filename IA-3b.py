import pandas as pd

# read_table() uses tab as the default delimiter
df = pd.read_table("students.txt")

print(df)