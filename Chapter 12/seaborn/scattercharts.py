import pandas as pd
import seaborn as sb
import matplotlib.pyplot as plt
# %%
data = pd.read_csv("iris.csv")
sb.scatterplot(data=data, x="petal_length", y="petal_width")
plt.show()

# %%
sb.scatterplot(data=data, x="petal_length", y="petal_width", hue="species")
plt.show()

# %%
sb.scatterplot(data=data, x="petal_length", y="petal_width", hue="species", style="species")
plt.show()
