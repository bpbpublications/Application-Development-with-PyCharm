import pandas as pd
import matplotlib.pyplot as plot

df = pd.DataFrame({
    'X': [1, 2, 3, 4, 5, 6, 7],
    'Y': [1, 4, 9, 16, 25, 36, 49]
})

plot.plot(df["X"], df["Y"])
plot.xlabel("Number")
plot.ylabel("Squares")
plot.show()

plot.scatter(df["X"], df["Y"])
plot.show()