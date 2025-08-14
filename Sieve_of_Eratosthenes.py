def sieve_of_eratosthenes(n):
    # Initialize a boolean list marking all numbers as potentially prime
    prime = [True] * (n + 1)
    prime[0], prime[1] = False, False  # 0 and 1 are not primes

    p = 2
    while p * p <= n:
        if prime[p]:
            # Mark multiples of p starting from p^2 as not prime
            for i in range(p * p, n + 1, p):
                prime[i] = False
        p += 1

    # Print all prime numbers
    for num in range(2, n + 1):
        if prime[num]:
            print(num, end=" ")

# Read input from user
limit = int(input("Find primes up to: "))
sieve_of_eratosthenes(limit)
