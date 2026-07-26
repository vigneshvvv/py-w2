user = {
    "name": "vignesh",
    "password": "Vignesh",
    "address": {
        "state": "TN",
        "city": "Chennai",
        "coordinates":{
            "lat": "-21.01",
            "lng":"231.323"
        }
    }
}

print(user["address"]["state"])
print(user["address"]["coordinates"]["lat"])