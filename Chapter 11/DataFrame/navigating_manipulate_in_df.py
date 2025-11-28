import pandas as pd

df = pd.read_csv('employees.csv')

print (df['city'])
print (df[['Age','Gender']])

#print(df['City'])
#print(df[['Age', 'Gender']])

#print(df.loc[1])
#print(df.loc[[1, 3]])

#print(df.iloc[1])
#print(df.iloc[[1, 3]])
#print(df.loc[1:5])

#print(df.iloc[1:5])

#print(df.iloc[:,4:6])

#print(df.iloc[1:3,4:6])

#print(df[df['Age'] > 25])

#print(df[(df['Age'] > 25) & (df['Gender'] == 'Male' )])

#print(df.query("Age > 25 and City == 'Bangalore'"))

#print(df.loc[1,'Gender'])
#print (df.iloc[1, 5])

#for i, row in df.iterrows():
 #   print(f"Index: {i}, Age: {row['Age']}, Gender: {row['Gender']}")

#for col_name, col_val in df.items():
 #   print(f"Column: {col_name} ")
 #   print(col_val)

#print(df.head(3))
#print(df.tail(2))

#Get column names
#print(df.columns)

#Get row indices
#print(df.index)

#print(df.dtypes)   # Data types of columns


#print(df.sort_values(by="Education", ascending=True))
#print(df.sort_values(by=["Education", "City"], ascending=[True, False]))

#Rename a column

# Rename one or multiple columns
#print(df.rename(columns={"Age": "age", "City": "city"}))

# Fill missing values
#df["City"].fillna("NA", inplace=True)

# Drop rows if there is any missing value
#df.dropna(inplace=True)

# Drop columns when all missing values in it
#df.dropna(axis="columns", how="all")

# replace a number with a number in the entire DataFrame
df.replace(25, 26, inplace=True)

# replace a string with another string in the entire DataFrame
df.replace("Male", "M", inplace=True)

# replace a list of strings with another set of strings
df.replace(["Male", "Female"], ["M", "F"], inplace=True)

# replace multiple string using a dictionary approach
df.replace({"Female":"F", "Male":"M"}, inplace=True)

# replace a string in a particular column with another string
df.replace({"Gender":"Male"},{"Gender":"M"})

# replace a string with a new string using a regular expression
df.replace("^Fe.*", "F",inplace=True, regex=True)

