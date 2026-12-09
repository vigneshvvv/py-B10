userName = "Vignesh"
password = "Vignesh"

attempt = 1

for i in range(3):
    userN = input("Enter your userName: ")
    passN = input("Enter your password: ")

    if userName == userN and password == passN:
        print("login successful")
        break
    else:
        print(f"Either username or password incorrect. attempts remaining {3-attempt}")
        attempt += 1


if attempt == 4:
    print("Maximum attempt reached")