# creating and writing excel file
# pip install openpyxl
import pandas as pd
s_d = {
    "RollNo": [101, 102, 103, 104],
    "Name": ["Anusha", "Babitha", "Charitha", "Tejaswi"],
    "Department": ["IT", "IT", "CSE", "ECE"],
    "Marks": [89, 92, 88, 85]
}
df = pd.DataFrame(s_d)
df.to_excel(
    "student.xlsx",
    sheet_name="student details",
    index=False
)

print("Data successfully written to students.xlsx")