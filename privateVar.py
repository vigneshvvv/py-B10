class UserData:
    id =0
    userName=""
    __lastName =""

    def setLastName(self,lastname):
        self.__lastName =lastname

    def getLastName(self):
        return self.__lastName



user= UserData()
user.id= 1
user.__lastName="deva"

user.setLastName("Abdul")

print(user.__dict__)

