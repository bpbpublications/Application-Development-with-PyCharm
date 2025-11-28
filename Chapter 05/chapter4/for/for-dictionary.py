colors = {"B": "Blue", "R":"Red",
          "G":"Green", "O": "Orange"}
for key, value in colors.items():
    print(key, value)

for key in colors.keys():
    print(key, colors[key])

for value in colors.values():
    print(value)