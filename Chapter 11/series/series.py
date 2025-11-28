import pandas as pd

s1 = pd.Series([1001, 1002, 1003, 1004, 1005])
s2 = pd.Series({1001:"John", 1002:"Bruce", 1003:"Ahmed",
                1004:"Steve", 1005:"Mike"})

print(s1)
print(s2)