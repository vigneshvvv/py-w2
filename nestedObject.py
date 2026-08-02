class Coordinates:
    def __init__(self, lat, lan):
        self.lat = lat
        self.lan = lan



class Address:
    def __init__(self, state, city, lat, lng):
        self.state = state
        self.city = city
        self.coordinates = Coordinates(lat, lng)

class UserInfo:
    def __init__(self, userName, age, state, city, lat, lng):
        self.userName = userName
        self.age = age
        self.address = Address(state, city, lat, lng)

user = UserInfo("John", 26, "TN", "Chennai", "10.4234243", "-23.23232")
print(user.__dict__)
print(user.address.state)
print(user.address.coordinates.lat, user.address.coordinates.lan)
print(user.address.coordinates.__dict__)