userName = "Vignesh"
password = "Vignesh"

attempt = 1

while attempt < 4:
    userN = input("Enter your username: ")
    passN = input("Enter your password: ")

    if userName == userN and password == passN:
        print("login successful")
        break
    else:
        print("Either userName or password is incorrect. please try again")
        attempt += 1

if attempt == 4 :
    print("Maximum attempt reached")