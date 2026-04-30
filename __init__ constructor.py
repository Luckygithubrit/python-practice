# init is 
# a special method in Python classes, known as a constructor. It is automatically called when an instance of the class is created. The purpose of the __init__ method is to initialize the attributes of the class with specific values.
#  The __init__ method takes at least one parameter, which is usually named self. The self parameter refers to the instance of the class that is being created. You can also include additional parameters in the __init__ method to allow for more flexible initialization of the class attributes.


class Car:
  wheels=4
  def __init__(self,name,speed):
    self.name=name
    self.speed=speed
  def display(self):
    print(self.wheels)
    print(self.name)
    print(self.speed)

c1=Car("bmw","200kmph")
c1.display()
print("\n")
c2=Car("volvo","34kmph")
c2.display()