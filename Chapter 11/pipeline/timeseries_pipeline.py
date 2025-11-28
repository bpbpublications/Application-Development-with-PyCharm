import pandas as pd

df = pd.read_csv('apple_stocks_data.csv')

# data cleaning
df = df.drop_duplicates()
df = df.dropna()
df = df.reset_index(drop=True)

df['Date'] = pd.to_datetime(df['Date'])
df['year'] = df['Date'].dt.year
new_df = df.groupby('year').agg({
    "High": ["max", "min"]
})

new_df1 = df.groupby('year')["High"].apply(lambda x: x.max() - x.min())
new_df1 = new_df1.sort_values(ascending=False)


