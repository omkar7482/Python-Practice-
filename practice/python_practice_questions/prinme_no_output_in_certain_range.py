def primes_up_to(limit):
	primes = []
	for number in range(2, limit + 1):
		is_prime = True
		for divisor in range(2, int(number**0.5) + 1):
			if number % divisor == 0:
				is_prime = False
				break
		if is_prime:
			primes.append(number)
	return primes


try:
	limit = int(input("Enter a number: "))
	primes = primes_up_to(limit)
	print(*primes)
	print("Count:", len(primes))
except ValueError:
	print("Please enter a valid integer.")
