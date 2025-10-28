# Open file and assign file object to a variable
file = open('sample.txt', 'r')
# Read contents of the file
print(file.read())
# Close the file
file.close()

# Open the file in read mode
file_read = open('sample.txt', 'r')
print("File in Read Mode -")
print(file_read.read())
file_read.close()

# Open the file in write mode (this will erase previous contents)
file_write = open('sample.txt', 'w')
# Write in the file
file_write.write("File in write mode ....\n")
file_write.write("Hi! I am Penguin. I am 1 yr old.\n")
file_write.close()

# Open the file in append mode (adds new content at the end)
file_append = open('sample.txt', 'a')
# Append to the file
file_append.write("File in append mode ....\n")
file_append.write("Hi! I am Penguin. I am 1 yr old again!\n")
file_append.close()

# Open file and read its contents
file = open('sample.txt', 'r')
print(file.read())
file.close()

# Open file and read its first 8 characters
file = open('sample.txt', 'r')
print("\nRead in parts\n")
print(file.read(8))
file.close()

# Append your name and age in the file
file = open('sample.txt', 'a')
file.write("Hi! I am Penguin and I am 1 yr old.\n")
file.close()
