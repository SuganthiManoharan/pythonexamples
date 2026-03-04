


def is_odd(N: int) -> bool:
    if N == 0:
        return False
    else:
        return is_even(N - 1)

def is_even(N: int) -> bool:
    if N == 0:
        return True

    else:
        return is_odd(N - 1)

print('is_odd(2)')

print(is_even(2))

def greatest_common_divisor(a, b):
    if b == 0:
        return a
    else:
        return greatest_common_divisor(b, a % b)
    
print(greatest_common_divisor(63, 70))


def is_prime_enchanced(num):
    """Checks if a number is a prime number."""
    if num <= 1:
        return False
    if num <= 3:
        return True
    if num % 2 == 0 or num % 3 == 0:
        return False
    i = 5
    while i * i <= num:
        if num % i == 0 or num % (i + 2) == 0:
            return False
        i += 6
    return True


def recursive_integer_sum(array):

    total = 0
    for i in array:
        if isinstance(i, int):
            total += i
        elif isinstance(i, list):
            total += recursive_integer_sum(i)
    return total

print(recursive_integer_sum([5, [4, "3"], 4, [3, [2.5, [1, 1]]]]))

def is_prime(x):
    if x > 1:
        for i in range(2, x//2 + 1):
            if x % i == 0:
                return False
        return True
    else:
        return False


def get_list_prime_number(n, m):
    prime_numbers = []
    for i in range(n, m+1):
        if is_prime(i):
            prime_numbers.append(i)
    return prime_numbers                

def sum_balanced_prime(n, m):    
    primes = get_list_prime_number(n,m)
    balanced_primes = []
    for i in range(1, len(primes)-1):
        prev_prime = primes[i-1]
        current_prime = primes[i]
        next_prime = primes[i+1]
        if current_prime == (prev_prime+ next_prime) /2 and '6' not in str(current_prime):
            balanced_primes.append(current_prime)
    return sum(balanced_primes) 


print("sum_balanced_prime(100, 300)")

print(sum_balanced_prime(100, 300))


def prime_factors(num):
    """Return the set of prime factors of num."""
    factors = set()
    d = 2
    while d * d <= num:
        while num % d == 0:
            factors.add(d)
            num //= d
        d += 1
    if num > 1:
        factors.add(num)
    return factors

def is_S_smooth(num, S):
    """Check if num is S-smooth (all prime factors <= S)."""
    if num == 1:
        return True
    for p in prime_factors(num):
        if p > S:
            return False
    return True

def digit_sum_even(num):
    sum=0
    for d in str(num):
        sum += int(d)    
    return sum % 2 == 0

def check_for_zero_four(num):
    return '0' not in str(num) and '4' not in str(num)

def G(S, n, m):
    total = 0
    for x in range(n, m+1):
        if is_S_smooth(x, S) and digit_sum_even(x) and check_for_zero_four(x):
            total += x
    return total

print(G(7, 100, 300))


def is_mirp(p):

    if not is_prime(p):
        return False

    # Get the reverse of the number
    s = str(p)
    reversed_p = int(s[::-1])

    # Check the two Mirp conditions:
    # 1. Reverse must be different from the original
    if reversed_p == p:
        return False
    
    # 2. Reverse must also be prime
    if is_prime(reversed_p):
        return True
    else:
        return False

def count_ones(x):

    return str(x).count('1')

def mirp_sum(n, m):
    total_sum = 0
    for num in range(n, m + 1):
        # 1. Check the digit constraint
        if count_ones(num) == 2:
            # 2. Check the Mirp constraint
            if is_mirp(num):
                total_sum += num
                
    return total_sum


print(mirp_sum(100, 1100))

