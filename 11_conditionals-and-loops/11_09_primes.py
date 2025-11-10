# Print out every prime number between 1 and 1000.
for num in range(1, 1001):
    if num > 1:
        for i in range(2, int(num**0.5) + 1):
            if (num % i) == 0:
                break
        else:
            print(num)