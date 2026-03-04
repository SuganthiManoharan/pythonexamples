def is_odd(N: int) :
    if N == 0:
        return False
    else:
        return is_even(N - 1)
    
def is_even(N: int) :
    if N == 0:
        return True

    else:
        return is_odd(N - 1)
    
print(is_even(2))

def greatest_common_divisor(a, b):
    if b == 0:
        return a
    else:
        return greatest_common_divisor(b, a % b)
    
print(greatest_common_divisor(70, 63))

def is_prime(x):
    if x > 1:
        for i in range(2, x//2 + 1):
            if (x % i) == 0:
                return False
        return True 
    else:
        return False  
    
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

def get_list_prime_number(n, m):
    prime_numbers = []
    for num in range(n, m + 1):
        if is_prime(num):
            prime_numbers.append(num)
    return prime_numbers

def check_for_six(num):
    return '6' in str(num)

def sum_balanced_primes(n,m) :
    primes = get_list_prime_number(n,m)
    balanced_primes = []
    for i in range(1, len(primes) - 1):
        prev_prime = primes[i - 1]
        current_prime = primes[i]
        next_prime = primes[i + 1]
        if current_prime == (prev_prime + next_prime) // 2 and not check_for_six(current_prime):
            balanced_primes.append(current_prime)
    return sum(balanced_primes)

print  (sum_balanced_primes(100,300))

def recursive_integer_sum(array):
    total = 0
    for i in array:
        if isinstance(i, int):
            total += i
        elif isinstance(i, list):
            total += recursive_integer_sum(i)
    return total

print(recursive_integer_sum([5, [4, "3"], 4, [3, [2.5, [1, 1]]]]))


def is_mirp(p):
    if not is_prime(p):
        return False
    
    reversed_p = int(str(p)[::-1])
    
    if p != reversed_p and is_prime(reversed_p):
        return True
    else:
        return False
    
def count_1(x):
    return str(x).count('1')

def mirp_sum(n ,m):
  total_sum = 0 
  for num in range(n, m + 1):
      if count_1(num)==2:
          if is_mirp(num):
              total_sum += num
  return total_sum

print(mirp_sum(100,1100))  

def prime_factors(num):
    factors = set()
    d = 2
    while d*d <= num:
        while (num % d) == 0:
            factors.add(d)
            num //= d
            d += 1
    if num > 1:
        factors.add(num)
    return factors

def digit_sum_even(num):
    sum=0
    for d in str(num):
        sum += int(d)
    return sum % 2 == 0

def check_for_zero_four(num):
    num_str = str(num)
    return '0' in num_str or '4' in num_str

def is_S_smooth(num, S):
    factors = prime_factors(num)
    for factor in factors:
        if factor > S :
            return False
    return True

def G(S, n, m):
    total = 0
    for x in range(n, m + 1):
        if is_S_smooth(x, S) and digit_sum_even(x) and not check_for_zero_four(x):
            total += x
    return total

print(G(7, 100, 300))   
