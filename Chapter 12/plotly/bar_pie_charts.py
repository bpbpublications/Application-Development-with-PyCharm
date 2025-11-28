import plotly.express as px
import pandas as pd

df = pd.read_csv('iris.csv')

fig = px.bar(df, x="sepal_width", y="sepal_length")
fig.show()

fig = px.bar(df, x="sepal_width", y="sepal_length", color="species")
fig.show()

fig = px.pie(df, values="sepal_length", names="species")
fig.show()