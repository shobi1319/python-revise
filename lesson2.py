# LIST — ek ordered collection of items

fruits = ["apple", "banana", "mango", "orange"]

# Accessing items — index starts from 0
print(fruits[0])    # apple
print(fruits[1])    # banana
print(fruits[-2])   # last item — orange

# Adding items
fruits.append("grapes")
print(fruits)

# Removing items
fruits.remove("banana")
print(fruits)

# Length of list
print(len(fruits))

# Loop through list
for fruit in fruits:
    print("Fruit:", fruit)


# DICTIONARY — key value pairs like a real dictionary

person = {
    "name": "Ahmed",
    "age": 22,
    "city": "Karachi",
    "is_student": True
}

# Accessing values
print(person["name"])
print(person["age"])

# Adding new key
person["salary"] = 50000
print(person)

# Updating existing key
person["age"] = 23
print(person["age"])

# Loop through dictionary
for key, value in person.items():
    print(f"{key}: {value}")