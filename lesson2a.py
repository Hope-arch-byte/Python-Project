# python list
cars=["Honda","Lexus","Surf","Toyota","Mazda","V8","Audi"]

print(cars)

# () these are parenthesis
# [] these are square brackets
# {} these are curly brackets

# accessing an item from a list using index

print(cars[1])

print(cars[6])

print(cars[3])
# slicing
print(cars[1:4])

print(cars[3:6])

print(cars[2:6])

print(cars[1:])



# adding an item to a list
cars.append("BMW")

print(cars)

cars.append("Subaru")

print(cars)

# inserting an item at a specific index
cars.insert(3,"RangeRover")
print(cars)

cars.insert(1,"Nissan")
print(cars)

cars.reverse()
print(cars)