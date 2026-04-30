# inheritenvce is a fundamental concept in object-oriented programming (OOP) that allows a new class (called a child or subclass) to inherit properties and behaviors (attributes and methods) from an existing class (called a parent or superclass). This promotes code reusability and establishes a natural hierarchical relationship between classes.

#it helps in code reuse and reduce duplicate code
# it makes program organised and easy to maintain
class Employee:
  def work(self):
    print("employees working")
class Developer(Employee):
  def code(self):
    print("developer developing the code")
class Tester(Employee):
  def test(self):
    print("tester")
d=Developer()
t=Tester()
d.code()
t.test()
t.work()
