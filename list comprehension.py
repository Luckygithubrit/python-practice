# list comprehension is a concise way to create lists in Python. 
# It allows you to generate a new list by applying an expression to each item in an iterable, while optionally filtering items using a condition. The syntax for list comprehension is as follows:
# new_list = [expression for item in iterable if condition]


# example of list comprehension
a=[i for i in range(1,4)]
print(a)
# example 2: create a list of squares of numbers from 1 to 5
squares=[i**2 for i in range(1,6)]
print(squares)
# example 3: create a list of even numbers from 1 to 10
even_numbers=[i for i in range(1,11) if i%2==0]
print(even_numbers)
a=[]
# or
for i in range(1,19):
  if(i%2==0):
    a.append(i)

print(a)

# bylucky