# dictionary is a built-in data type in Python that allows you to store and manage data in key-value pairs. Each key in a dictionary is unique, and it is associated with a value. You can use dictionaries to store various types of data, such as strings, numbers, lists, or even other dictionaries.
# creating a dictionary
a={"name":"lucky","age":21,"college":"lpu"}
# accessing values in a dictionary
print(a["name"])  # Output: lucky
print(a["age"])   # Output: 21
# modifying values in a dictionary
a["age"]=22
print(a["age"])   # Output: 22
# adding key-value pairs to a dictionary
a["course"]="btech"
print(a)  # Output: {'name': 'lucky', 'age': 22, 'college': 'lpu', 'course': 'btech'}
# removing key-value pairs from a dictionary
del a["college"]
print(a)  # Output: {'name': 'lucky', 'age': 22, 'course': 'btech'}
# checking for the presence of a key in a dictionary
print("name" in a)  # Output: True
print("college" in a)  # Output: False
# getting the keys, values, and items of a dictionary
print(a.keys())    # Output: dict_keys(['name', 'age', 'course'])
print(a.values())  # Output: dict_values(['lucky', 22, 'btech'])
print(a.items())   # Output: dict_items([('name', 'lucky'), ('age', 22), ('course', 'btech')])
# length of a dictionary
print(len(a))  # Output: 3
# clearing a dictionary
a.clear()
print(a)  # Output: {}



# bylucky