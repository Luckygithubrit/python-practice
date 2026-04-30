# file handling is a way to read and write files in Python. It allows you to work with files on your computer, such as text files, CSV files, and more. The basic syntax for file handling in Python is as follows:
# open(file, mode) - This function is used to open a file. The 'file' parameter is the name of the file you want to open, and the 'mode' parameter specifies how you want to open the file (e.g., 'r' for reading, 'w' for writing, 'a' for appending).

# write
file=open("data.txt","w")
file.write("hi lucky how are you")
file.close()
# read

file=open("data.txt","r")
print(file.read())
file.close()

# append
file=open("data.txt","a")
file.write("\nsfef\nfjbji")
file.close()


# bylucky