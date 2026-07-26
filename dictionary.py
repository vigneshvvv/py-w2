dt = {
    "name": "Vignesh",
    "password": "Vignesh"
}

print(dt["name"])
dt["password"] = "Vignesh@123"
print(dt)
# print(dt["age"])
print(dt.get("age"))
dt["department"] = "DEV"
print(dt)

dt.update({
    "password": "Vignesh@321",
    "department": "TESTING"
})

print(dt)
print(dt.keys())
print(dt.values())

for key, value in dt.items():
    if value == "Vignesh@321":
        print("value exist")