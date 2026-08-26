# Readig an excel file
import pandas as pd
df = pd.read_excel(
    "student.xlsx",
    sheet_name="student details"
    )
print("Data read from excel file:")
print(df)