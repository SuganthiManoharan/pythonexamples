
def getdigits(n):
    digits = []
    while n > 0:
        digit = n % 10
        digits.append(digit)
        n //= 10
    return digits


def findfactorial(n):
    factorial =1
    number =1
    if n==0 or n==1:
        return 1
    else:
        while number <= n:
            factorial = factorial * number
            number += 1
    return factorial

def sumfactorial(digits):
    sum=0
    for digit in digits:
        sum += findfactorial(digit)
    return sum

def interestingnumber(n):
    digits = getdigits(n)
    if  n == sumfactorial(digits):
        return True
    else:
        return False

print(interestingnumber(146))
    
def getDigitsfactorialsuminrange(n):
    sum = 0
    interesting_numbers = []
    for n in range(10, n):
        if interestingnumber(n):
            interesting_numbers.append(n)
            sum += 1
    print("Interesting numbers:", interesting_numbers)
    return sum

print(getDigitsfactorialsuminrange(100000))



        