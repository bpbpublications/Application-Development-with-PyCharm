import pandas as pd

df = pd.read_csv('apple_stocks_data.csv')

def clean_data(dataframe):
    dataframe = dataframe.drop_duplicates()
    dataframe = dataframe.dropna()
    dataframe = dataframe.reset_index(drop=True)
    return dataframe

def manipulate_data(dataframe, date_col, new_col):
    dataframe[date_col] = pd.to_datetime(df[date_col])
    dataframe[new_col] = dataframe[date_col].dt.year
    return dataframe

def analyze_data(dataframe,group_col, stock_col):
    years_max_change = dataframe.groupby(group_col)[stock_col].apply(lambda x: x.max() - x.min())
    new_df1 = years_max_change.sort_values(ascending=False)
    return new_df1


pipeline = (df.pipe(clean_data)
            .pipe(manipulate_data,date_col='Date', new_col='year')
            .pipe(analyze_data, group_col='year', stock_col='High'))

pipeline


