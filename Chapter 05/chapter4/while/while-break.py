str = "Hello World"
n = 0
while n < len(str):
    if str[n] == 'o':
        print("Letter 'o' is at",n)
        break
    n += 1

