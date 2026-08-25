cal = input("type in i for int calculator and f for float calculator")
# int calculator
if "i" in cal:

    type = input("type d to divide or  type m to multiply or a to add and s to subtract")


    if "d" in type:
        x = int(input("Add your first number to be divided: "))
        y = int(input("Add the second number that will divide the first number: "))
        print(x / y)
    
    if "m" in type:
        x = int(input("Add your first number to be multiplied: "))
        y = int(input("Add the second number that will multiply the first number: "))
        print(x * y)
    
    if "a" in type:
        x = int(input("number one"))
        y = int(input("number two"))
        print(x + y)
    
    if "s" in type:
        x = int(input("type the number you will subtract"))
        y = int(input("type the number that will subtract the first number"))
        print(x - y)