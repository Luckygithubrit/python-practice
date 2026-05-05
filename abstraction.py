# abstraction = 
# "This is an abstraction layer for the project. It provides a simplified interface to interact with the underlying complex system. The abstraction layer hides the complexities and allows users to work with a more intuitive and user-friendly interface. It is designed to improve usability and reduce the learning curve for users who may not be familiar with the technical details of the system."
#HIDING INTERNAL DETAILS AND SHOWING ONLY ESSENTIAL FEATURES OF THE OBJECT
#SHOWING ONLY WHAT USER NEEDS 

from abc import ABC,abstractmethod
class atm:
  @abstractmethod
  def withdraw(self):
    pass
class sbi(atm):
  def withdraw(self):
    print("MONEY WITHDRAWL FROM SBI")

class hdfc(atm):
  def withdraw(self):
    print("money withdraw succesful from hdfc")
atm1=sbi()
atm2=hdfc()

atm2.withdraw()
