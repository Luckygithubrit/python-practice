class Employee:
  def work(self):
    print("seffe")
class lucky(Employee):
  def execute(self):
    super().work()

  def work(self):
    print("developer")
class lucky1(Employee):
  
  def work(self):
    print("sdfsd")
a=lucky()
b=lucky1()
a.execute()
b.work()