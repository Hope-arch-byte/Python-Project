# dictionary
# is a list of key value pairs

person={
    "firstname":"John",
    "lastname":"Doe",
    "age":20,
    "salary":5000,
    "favourite_colors":["blue","green","yellow"]
}

print(person)

# accessing an item on the dictionary
print(person["age"])

print(person["salary"])

print(person["favourite_colors"])

# updating items on the dictionary
person["age"]=34

print(person)

person["salary"]=20000

print(person)

person["firstname"]="Hope"
person["lastname"]="Gathoni"

print(person)

# adding itemsto the dictionary

person["passport"]="aq123r8"
print(person)

person["hobbies"]=["reading","swimming","Nature walks"]
print(person)

del person["firstname"]
print(person)

del person["lastname"]
print(person)

person["name"]="Abby Claire"
print(person)