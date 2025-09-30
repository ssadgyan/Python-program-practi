# f =open("example.txt","w")
with open("example.txt", "w+") as f:
f.write("Hello, World!")
f.close()
file = open("example.txt", "r")
# content = f.read()
print(file.read())

# using with statement

