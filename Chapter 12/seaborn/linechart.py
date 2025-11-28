import seaborn as sb
import matplotlib.pyplot as plt
# %%
flights = sb.load_dataset("flights")
sb.lineplot(data=flights, x="year", y="passengers")
plt.xlabel("Year")
plt.ylabel("No of Passengers")
plt.show()
