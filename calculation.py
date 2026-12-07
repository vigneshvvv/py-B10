a = int(input("Enter a number A: "))
b = int(input("Enter a number B: "))
operation = input("Enter a operation to perform 1. addition 2.Sub 3.multiplication 4.division")

if operation == "1":
    print(a+b)
elif operation == "2":
    print(a-b)
elif operation == "3":
    print(a*b)
elif operation == "4":
    print(a/b)
else:
    print("Invalid operation..please enter a valid one")