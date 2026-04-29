# definition = "A loop is a programming construct that allows you to execute a block of code repeatedly until a certain condition is met."
# types_of_loops = ["for loop", "while loop"]


# for loop

# exmple1: counting from 0 to 9

a=input("enter the name");
for i in range(10):
  print(a)


#example2: print from 1 to 10
a=int(input("enter the name"))
b=int(input("enter the numb"))
for i in range(a,b):
  print(i)
  
# exmple3: print number from 1 to 10 with a difference of 2
a=int(input("enter the name"))
b=int(input("enter the numb"))
c=int(input("difference of a number"))
for i in range(a,b,c):
  print(i)

# example4 = "The code snippet will print 'true' for numbers that are divisible by 3 and 'false' for numbers that are not divisible by 3, for the numbers from 1 to 9."
for i in range(1,10):
  if(i%3==0):
    print("true")
  else:
    print("false")
    
    
# continue
for i in range(1,10):
  if(i==3):
    continue;
  print(i)
# break
for i in range(1,10):
  if(i==3):
    break;
  print(i)


# individual_characters = "lucky with separator"

name="lucky"
for i in name:
  print(i,end="-")
  
  
  
# while loop is a control flow statement that allows code to be executed repeatedly based on a given Boolean condition. The loop will continue to execute as long as the condition is true. Once the condition becomes false, the loop will stop executing.

# example of while loop

i=1
while(i<=5):
  print("lucky")
  i+=1
# example 2

a=input("enter the number")
while(a==""):
    a=input("enter th name")



# by lucky