def getdigits(n):
    digits = []
    while n > 0:
        digit = n % 10
        digits.append(digit)
        n //= 10
    return digits


def digit_power_sum(n, power):
    digits = getdigits(n)
    total = 0
    digit_power_sum =0
    for digit in digits:
        total += digit
    digit_power_sum = total**power
    return digit_power_sum



def is_intersting_number (n):
    if n <= 0:
        return False
    power=1
    while True:
        dps = digit_power_sum(n, power)
        print(dps)
        if dps == n:
            return True
        elif dps > n or dps==1:
            return False
        power += 1

def get_all_interesting_numbers_up_to(lower_limit, limit):
    interesting_numbers = []
    for num in range(lower_limit, limit + 1):
        if is_intersting_number(num):
            interesting_numbers.append(num)
    return interesting_numbers

print(get_all_interesting_numbers_up_to(11,100))

def findfactorial(n):
    factorial=1
    number =1
    if n==0 or n==1:
        return 1
    else:
        while (number <= n):
            factorial = factorial * number
            number += 1

    return factorial

def sumfactorial(digits):
    sum=0
    for digit in digits:
        sum += findfactorial(digit)
    return sum
    
def getDigitsfactorialsuminrange(n):
    sum = 0
    interesting_numbers = []
    for n in range(10, n):
        digits = getdigits(n)
        if  n == sumfactorial(digits):
            interesting_numbers.append(n)
            sum=sum=1
        return interesting_numbers, sum
    
print(getDigitsfactorialsuminrange(50000))
        




