import pandas as pd

data = [[1001, 'John'], [1002, 'Bruce'], [1003, 'Ahmed'],
        [1004, 'Steve'], [1005, 'Mike'] ]

# Create the pandas DataFrame with columns
df = pd.DataFrame(data, columns=['ID', 'Name'])
print(df)