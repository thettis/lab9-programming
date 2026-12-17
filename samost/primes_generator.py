def primes():
    n = 2
    while True:
        is_prime = True
        for d in range(2, n):
            if n % d == 0:
                is_prime = False
                break
        if is_prime:
            yield n
        n += 1


gen = primes()
for _ in range(20):
    print(next(gen), end=" ")
print()
