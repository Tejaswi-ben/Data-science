# Writing data into a json file
import pandas as pd
s_d={
    "RollNo":[101,102,103,104],
     "Name":["Anusha","Babitha","Charitha","Tejaswi"],
     "Department":["IT","IT","CSE","ECE"],
     "Marks":[89,92,88,85]
}
df=pd.DataFrame(s_d)
df.to_json(
    "student.json",
    orient="records",
    indent=4
)
print("JSON file created sucessfully")