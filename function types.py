# types:

# default arguments

# definition = "Default arguments are values that are assigned to parameters in a function definition. If the caller does not provide a value for that parameter, the default value will be used. This allows functions to be called with fewer arguments than they are defined to accept, providing flexibility and convenience in function calls."

def lucky(name):
  print("hello",name)
lucky("lucky")



# keyword arguments


# definition = "Keyword arguments are a way to pass arguments to a function by explicitly specifying the parameter names along with their corresponding values. This allows you to provide arguments in any order, as long as you specify the parameter names. Keyword arguments enhance code readability and make it easier to understand which values are being passed to which parameters."

def lucky(name,age):
  print(name,age)
lucky(age=23,name="lucky")


# multiple return values


# definition = "Multiple return values refer to the ability of a function to return more than one value. In Python, you can return multiple values from a function by separating them with commas. The returned values are typically packed into a tuple, which can be unpacked when the function is called. This feature allows functions to provide more information or results without needing to return a single composite data structure."

def lucky(x,y):
  return(x+y,x-y,x*y)
a,b,c=lucky(10,20)
print(a)
print(b)
print(c)



# list as argument\
  
  
  # definition = "A list can be passed as an argument to a function in Python. When a list is passed to a function, it is passed by reference, meaning that any modifications made to the list within the function will affect the original list outside the function. This allows you to manipulate and work with lists directly within functions, making it easier to perform operations on collections of data."
  
a=[1,23,4]
def lucky(b):
  print("sum is",sum(b))
  print("max is",max(b))
  print("min is",min(b))

lucky(a)



# lambda function


# definition = "A lambda function is a small anonymous function in Python that can have any number of arguments but can only have one expression. It is defined using the lambda keyword, followed by the arguments, a colon, and the expression. Lambda functions are often used for short, simple functions that are not intended to be reused elsewhere in the code."

# example of lambda function
square=lambda x:x*x
square(2)



# bylucky

        