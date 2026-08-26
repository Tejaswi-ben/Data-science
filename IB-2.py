# Reading a JSON file using read_json()
import pandas as pd
df = pd.read_json("student.json")
print("Student Data")
print(df)