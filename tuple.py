# tuple is 
# a built-in data type in Python that is used to store an ordered collection of items. It is similar to a list, but unlike lists, tuples are immutable, meaning that once they are created, their contents cannot be changed.

# creating a tuple
a = (1, 2, 3, 4, 5)
# accessing elements in a tuple
print(a[0])  # Output: 1
print(a[1])  # Output: 2  
# modifying elements in a tuple (this will raise an error)
# a[0] = 10  # This will raise a TypeError
# adding elements to a tuple (this will raise an error)
# a.append(6)  # This will raise an AttributeError
# removing elements from a tuple (this will raise an error)
# a.remove(2)   # This will raise an AttributeError
# slicing a tuple
print(a[1:4])  # Output: (2, 3, 4)
# length of a tuple
print(len(a))  # Output: 5
# counting occurrences of an element in a tuple
print(a.count(2))  # Output: 1
# finding the index of an element in a tuple
print(a.index(3))  # Output: 2

# bylucky