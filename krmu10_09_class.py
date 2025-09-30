#WAP to design a simple calculater for addition , subtraction, multiplication and division operation.

#WAP to find the sum of N  natural numbers .

# WAP to find the factorial of a number.

#WAP to count vowels in a string.

#WAP to sum of all digits of a number.



# first program to find the sum of N natural numbers

n=int(input("Enter a number: "))
sum=0
for i in range(1,n+1):
    sum=sum+i
print("The sum of first",n,"natural numbers is:",sum)

# second program to find the factorial of a number
num=int(input("Enter a number: "))
factorial=1
for i in range(1,num+1):
    factorial=factorial*i
print("The factorial of",num,"is:",factorial)

# third program to count vowels in a string
string=input("Enter a string: ")
vowels="aeiouAEIOU"
count=0
for char in string:
    if char in vowels:
        count=count+1  
print("The number of vowels in the string is:",count)
 

# fourth program to sum of all digits of a number
number=int(input("Enter a number: "))
sum=0
while number>0:
    digit=number%10
    sum=sum+digit
    number=number//10
print("The sum of all digits is:",sum)




#fifth program to design a simple calculator for addition , subtraction, multiplication and division operation.
def add(x, y):
    return x + y
def subtract(x, y):
    return x - y
def multiply(x, y):
    return x * y
def divide(x, y):
    return x / y
print("Select operation.")
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")
choice = input("Enter choice(1/2/3/4): ")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
if choice == '1':
    print(num1,"+",num2,"=", add(num1,num2))
elif choice == '2':
    print(num1,"-",num2,"=", subtract(num1,num2))
elif choice == '3':
    print(num1,"*",num2,"=", multiply(num1,num2))
elif choice == '4':
    print(num1,"/",num2,"=", divide(num1,num2))


