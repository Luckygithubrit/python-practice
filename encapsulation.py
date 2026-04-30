# encapsulation is a fundamental concept in object-oriented programming (OOP) that refers to the bundling of data and methods that operate on that data within a single unit, typically a class. It also involves restricting direct access to some of an object's components, which is a means of preventing unintended interference and misuse of the data.
# In Python, encapsulation is achieved through the use of access modifiers. The most common access modifiers are:
# 1. Public: Attributes and methods that are accessible from anywhere. They are defined without any leading underscores.
# 2. Protected: Attributes and methods that are intended to be accessed only within the class and its subclasses. They are defined with a single leading underscore (e.g., _attribute).
# 3. Private: Attributes and methods that are intended to be accessed only within the class. They are defined with a double leading underscore (e.g., __attribute). Private attributes and methods cannot be accessed directly from outside the class, but they can be accessed through public methods that provide controlled access to them.

class Bank:
  def __init__(self):
    self.__balance=1000 #private
  def show_balance(self):
    print(self.__balance)
  def deposit(self,amount):
    self.__balance+=amount
  def withdraw(self,amount):
    self.__balance-=amount
b=Bank()
b.__balance=0
b.deposit(200)
b.withdraw(100)
b.show_balance()