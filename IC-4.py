# Reading all sheets from an excel file
import pandas as pd
excel_data = pd.read_excel(
    "students.xlsx",
    sheet_name=None
)
print("Available Sheets:")
print(excel_data.keys())
for sheet in excel_data.keys():
    print("\nSheet:", sheet)
    print(excel_data[sheet])