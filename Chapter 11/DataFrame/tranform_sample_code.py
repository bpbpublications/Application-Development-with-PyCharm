import pandas as pd

df = pd.read_csv('employees.csv')

#df_new = df["Age"].apply(lambda x: x+5 if x > 30 else x)
#print(df_new)


#df["age_diff_to_av"] = df.groupby("City")["Age"].transform(lambda x: x - x.mean() )
#print(df)

#grouped_df = df.filter(lambda x: x["Age"] > 25)
filtered_df = df.groupby("Education").filter(lambda x: x["Education"].count() > 100)
print(filtered_df)