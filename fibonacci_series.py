def fibonacci_series(n):
	a, b = 0, 1
	result = []
	for _ in range(n):
		result.append(a)
		a, b = b, a + b
	return result


number = int (input("Enter the number of terms: "))

print(fibonacci_series(number))
