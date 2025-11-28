import pandas as pd

emp_data = {
    "ID": [1001, 1002, 1003, 1004, 1005],
    "Name": ["John","Bruce", "Ahmed", "Steve", "Mike"]
}
df = pd.DataFrame(emp_data)

print(df)
print(df.describe())
