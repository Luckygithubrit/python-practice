# sets is:
# a built-in data type in Python that represents an unordered collection of unique elements. Sets are mutable, meaning you can add or remove elements from them. They are defined using curly braces {} or the set() constructor.
# creating a set
a={1, 2, 3, 4, 5}
# accessing elements in a set (sets do not support indexing)
# print(a[0])  # This will raise a TypeError  
# adding elements to a set
a.add(6)
print(a)  # Output: {1, 2, 3, 4, 5, 6}
# removing elements from a set
a.remove(2)
print(a)  # Output: {1, 3, 4, 5, 6}
# set operations
b={4, 5, 6, 7, 8}
# union
print(a.union(b))  # Output: {1, 3, 4, 5, 6, 7, 8}
# intersection
print(a.intersection(b))  # Output: {4, 5, 6}
# difference
print(a.difference(b))  # Output: {1, 3}
# symmetric difference
print(a.symmetric_difference(b))  # Output: {1, 3, 7, 8}
# length of a set
print(len(a))  # Output: 5
# checking for membership in a set
print(3 in a)  # Output: True
print(2 in a)  # Output: False
# discarding an element from a set (does not raise an error if the element is not present)
a.discard(2)  # This will not raise an error
print(a)  # Output: {1, 3, 4, 5, 6}



# bylucky