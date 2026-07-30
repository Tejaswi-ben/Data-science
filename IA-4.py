# Program 4: Writing Data into a Tab-Delimited Table File

import pandas as pd

student_data = {
    "Roll No": [101, 102, 103, 104],
    "Name": ["Anusha", "Babitha", "Charitha", "Tejaswi"],
    "Department": ["IT", "IT", "CSE", "ECE"],
    "Percentage": [89, 92, 88, 85]
}

# Create DataFrame
df = pd.DataFrame(student_data)

# Writing data into a tab-delimited file
df.to_csv("student_output.txt", sep="\t", index=False)

print("Data successfully written to student_output.txt")