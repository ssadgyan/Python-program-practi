#wap that reads an integer and prints the sum of its digits.
num = int(input("Enter a number: "))
sum_of_digits = 0
while num > 0:
    digit = num % 10
    sum_of_digits += digit
    num //= 10
print("The sum of the digits is:", sum_of_digits)

