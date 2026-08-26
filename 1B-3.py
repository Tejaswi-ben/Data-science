import pandas as pd
from io import StringIO
json_data = """
[
    {
        "RollNo": 101,
        "Name": "Anusha",
        "Department": "IT",
        "Marks": 89
    },
    {
        "RollNo": 102,
        "Name": "Babitha",
        "Department": "IT",
        "Marks": 92
    },
    {
        "RollNo": 103,
        "Name": "Charitha",
        "Department": "CSE",
        "Marks": 88
    }
]
"""
df = pd.read_json(StringIO(json_data))
print("Student Data")
print(df)