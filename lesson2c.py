# dictionary is a collection of key-value pairs

person = {
    "firstname": "John",
    "lastname": "Doe",
    "age": 20,
    "salary": 5000,
    "favoritecolor": ["blue", "green","red"],
}

print(person)

# accessing values in a dictionary
print(person["age"])
print(person["salary"])
print(person["firstname"])
print(person["lastname"])
print(person["favoritecolor"])

# updating items in the dictionary

person["age"] = 30
print(person)

person["salary"] = 20000
print(person)

person["firstname"] = "Alvin"
print(person)


# adding items on the dictionary
person["passportnumber"] = "A1234567"
print(person)

person["idnumber"] = 1452126582
print(person)

# deleting items from the dictionary
del person["lastname"]
print(person)


del person["age"]
print(person)


del person["firstname"]
print(person)


person["Name"]="John Doe"
print(person)


person["Hobbies"]=["Footaball","Swimming","gaming"]
print(person)

