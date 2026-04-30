# exceptional handling is a way to handle errors and exceptions that may occur in your code. It allows you to write code that can gracefully handle errors and continue executing without crashing the program. The basic syntax for exceptional handling in Python is as follows:
# try:
#     # code that may raise an exception
# except ExceptionType:
#     # code to handle the exception
# example of exceptional handling
try:
  a=10/0
  print(a)
except:
  print("cannot divisible by zero")
  
# using else block
try:
  a=int(input("enter a number: "))
  print(a)
except:
  print("cannot divisible by zero")
else:
  name=input("enter your name:")
  print("your name is ",name)
  
  
# Using finally block
try:
  a=int(input("enter a number: "))
  print(a)
except:
  print("cannot divisible by zero")
else:
  name=input("enter your name:")
  print("your name is ",name)
finally:
  print("finished")
  
  # bylucky