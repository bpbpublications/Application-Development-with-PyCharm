import pandas as pd

df = pd.read_csv('employees.csv')

print(df["JoiningYear"].min())
print(df[["JoiningYear","PaymentTier"]].min())

group_by_city = df.groupby('City')["JoiningYear"].min()
print(group_by_city)

group_by_city2 = df.groupby('City').agg({
    "JoiningYear": ["min", "max"],
    "Age": ["min", "max", "mean", "median"]
})
print(group_by_city2)
