users = [
    {
        "userName": "Sathish",
        "password": "Sathish"
    },
    {
        "userName": "Rahul",
        "password": "Rahul"
    },
    {
        "userName": "Amoth",
        "password": "Amoth"
    }
]

def login():
    global users
    attempts = 1
    while attempts >0:
        if attempts == 4:
            print("Maximum attempts reached..please try again after sometime")
            break

        userN= input("Enter your userName: ")
        passN = input("Enter your password: ")
        isLoggedIn = False

        for user in users:
            if user["userName"] == userN and user["password"] == passN:
                isLoggedIn = True
                break

        if isLoggedIn:
            print("login successfull")
            break
        else:
            print(f"either username or password incorrect. attempts remaining {3-attempts}")
            attempts += 1

def registration():
    global users
    userN = input("Enter your userName: ")
    passN = input("Enter your password: ")

    isPresent = False
    for user in users:
        if user["userName"] == userN:
            isPresent= True
            break

    if isPresent:
        print("userName already present..please login")
    else:
        users.append({
            "userName": userN,
            "password": passN
        })
        print("registered successfully...redirecting to login..")
        login()

def forgotPassword():
    global users
    userN = input("Enter your userName: ")
    passN = input("Enter your password: ")

    for user in users:
        if user["userName"] == userN:
            user["password"] = passN
            print("password reset successfull..redirecting to login")
            login()
            break

    

    


operation = input("Enter operation you have to perform 1.Login 2.Registration 3.resetPassword")
if operation == "1":
    login()
elif operation == "2":
    registration()
elif operation == "3":
    forgotPassword()
else:
    print("Invalid operation")