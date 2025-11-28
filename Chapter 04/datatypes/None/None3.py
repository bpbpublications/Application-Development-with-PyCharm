import re
var = "We have oranges, apples and bananas in our fridge"
match = re.match(var, 'carrot')
if match is None:
    print('no match is found')
else:
    print(match)