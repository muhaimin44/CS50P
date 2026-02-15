ex = input('Expression: ').split(' ')
x = float(ex[0])
y = ex[1]
z = float(ex[2])
if y == '+':
    print(x+z)
elif y == '-':
    print(x-z)
elif y == '*':
    print(x*z)
elif y =='/':
    print(x/z)