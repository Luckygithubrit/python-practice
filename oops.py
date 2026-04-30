
# oops stands for object-oriented programming. It is a programming paradigm that uses objects and classes to organize code and data.


# class is a blueprint for creating objects. It defines the attributes and behaviors of the objects that will be created from it. A class can have variables (called attributes) and functions (called methods) that define the properties and actions of the objects created from it. Classes are used to create reusable code and to model real-world entities in programming.
class Car:
  name="tesla"
  colour="black"
# objects are instances of a class. They are created using the class as a blueprint and can have their own unique attributes and behaviors. Objects can interact with each other and can be used to model real-world entities and their relationships.
c1=Car()
print(c1.name)
print(c1.colour)

# functtion in class is called method. Methods are functions that are defined within a class and are used to perform specific actions on the objects created from the class. They can access and modify the attributes of the objects and can also take parameters to perform specific tasks. Methods are an essential part of object-oriented programming and help in defining the behavior of the objects created from a class.

class Lucky:
  def studentdetails(self):
    print("hello students")
s1=Lucky()
s1.studentdetails()

# exmple
class Lucky:
  def studentdetails(cls,name,age):
    print(name,age)
s1=Lucky()
# print(s1)
s1.studentdetails("lucky",23)