def login_verification():

 print("TRY TO LOGIN")




username = input("Enter username: ")
password = input("Enter password: ")

name=input("Enter again user name: ")
pas=input("Enter again password: ")


if username == name  and password == pas:
    print("Login successful!")
else:
 
    print("Invalid username or password." login_verification())