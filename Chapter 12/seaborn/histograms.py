import seaborn as sb
import matplotlib.pyplot as plt
# %%
flights = sb.load_dataset("flights")
sb.histplot(data=flights, x="year")
plt.show()

# %%
sb.histplot(data=flights, y="year")
plt.show()

# %%
sb.histplot(data=flights, x="year", kde=True)
plt.show()