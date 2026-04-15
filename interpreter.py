# expression = input("Expression: ")
# expression = eval(expression)
# print(float(expression))

expression = input("Expression: ")
x, y, z = expression.split(" ")
x = float(x)
z = float(z)
operator = y

if operator == "+":
    print(x + z)
elif operator == "-":
    print(x - z)
elif operator == "*":
    print(x * z)
elif operator == "/":
    if z == 0:
        print("Can't divide by 0")
    else:
        print(x / z)
else:
    print("invalid expression")