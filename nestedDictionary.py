user = {
    "id": 1,
    "firstName": "Vignesh",
    "lastName": "Kumar",
    "address":{
        "state": "TN",
        "city" : "Chennai",
        "coordinates":{
            "lat": 0.002232,  
            "lng":34.53433      
            }
    },
    "techSkills": ["Java", "Python", "JS"]
}

print(user["firstName"])
print(user["address"]["state"])
print(user["address"]["coordinates"]["lat"])
print(user["techSkills"][1])