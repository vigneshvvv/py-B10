class Address:
    def __init__(self,state,city):
        self.state = state
        self.city=city


class UserData:
    def __init__(self,id, name, address):
        self.id = id
        self.name = name
        self.addresss = address

add = Address("TN", "Chennai")
user = UserData(1,  "Venat", add)

print(user.__dict__)
print(user.addresss.city)