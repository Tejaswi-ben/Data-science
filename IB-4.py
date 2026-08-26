# parsing json data from on online url
import pandas as pd
url = "https://jsonplaceholder.typicode.com/users"
df = pd.read_json(url)
print("JSON Data")
print(df.head())