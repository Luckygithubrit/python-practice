# polymorphism is a fundamental concept in object-oriented programming that allows objects of different classes to be treated as objects of a common superclass. It enables a single interface to represent different underlying forms (data types). Polymorphism can be achieved through method overriding and method overloading.

# Method Overriding: This occurs when a subclass provides a specific implementation of a method that is already defined in its superclass. The method in the subclass overrides the method in the superclass, allowing for dynamic method dispatch.




# polymorphism 
class lucky:
  def work(self):
    print("developer")
class lucky1:
  def work(self):
    print("sdfsd")
a = lucky()
b = lucky1()  
a.work()  # Output: developer
b.work()  # Output: sdfsd




# Method Overloading: This occurs when multiple methods in the same class have the same name but different parameters. Python does not support method overloading in the traditional sense, but it can be achieved using default arguments or variable-length arguments.
class Calculator:
  def add(self, a, b):
    return a + b

  def add(self, a, b, c=0):
    return a + b + c
calc = Calculator()
print(calc.add(2, 3))       # Output: 5 
print(calc.add(2, 3, 4))    # Output: 9


  
  