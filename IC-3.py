# writing multiple dataframes into different excel sheets
import pandas as pd
df1 = pd.DataFrame({
    "RollNo": [101, 102, 103],
    "Name": ["Anusha", "Babitha", "Charitha"],
    "Department":["IT","IT","CSE"],
    "Marks": [89, 92, 88]
})
df2 = pd.DataFrame({
    "Course_id": ["c104", "c105", "c106"],
    "Course_Name": ["Python", "DS", "ML"],
    "Credits": [4,5, 3]
})
with pd.ExcelWriter("students.xlsx") as writer:
    df1.to_excel(writer, sheet_name="Students1", index=False)
    df2.to_excel(writer, sheet_name="Students2", index=False)

print("Multiple DataFrames written successfully")