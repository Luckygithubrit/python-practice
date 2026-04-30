# string methods are built-in functions that allow you to manipulate and work with strings in Python. Some common string methods include:


# # string is a built-in data type in Python that is used to represent text. It is a sequence of characters enclosed in single quotes (' '), double quotes (" "), or triple quotes (''' ''' or """ """). Strings are immutable, meaning that once they are created, their contents cannot be changed.


# creating a string
a = "Hello, World!"
# accessing characters in a string
print(a[0])  # Output: H  
print(a[7])  # Output: W
# slicing a string
print(a[0:5])  # Output: Hello
# string methods

# upper
print(a.lower())  # Output: hello, world!
a=input("enter the name").upper()
print("your name is",a)

# replace is used to replace occurrences of a substring with another substring in a string.

print(a.replace("Hello", "Hi"))  # Output: Hi, World!

# split is used to split a string into a list of substrings based on a specified delimiter. By default, the delimiter is whitespace.  

print(a.split(", "))  # Output: ['Hello', 'World!']

# strip is used to remove leading and trailing whitespace from a string.

a=input("enter the name").strip()
print("your name is",a)

# count is used to count the number of occurrences of a substring in a string.

print(a.count("o"))  # Output: 2

# find is used to find the index of the first occurrence of a substring in a string. If the substring is not found, it returns -1.

print(a.find("World"))  # Output: 7


# bylucky