import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('employees.csv')

df.groupby(['PaymentTier']).size().plot(kind = "bar")
plt.show()

df.groupby(['JoiningYear']).size().plot(kind = "bar")
plt.show()

df.groupby(['Age']).size().plot(kind = "bar")
plt.show()


