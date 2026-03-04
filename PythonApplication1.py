def is_multiple_of_3(number):
    if number % 3== 0:
        return True
    else: 
        return False
    
def division_by_3(n):

    current_number = n
    while  is_multiple_of_3(current_number):
        current_number //= 3
        print("current_number:", current_number)
   
    print("Division count by 3:", count)
    return current_number

def find_factorial(num):
    factorial =1
    number =1
    if num==0 or num==1:
        return 1
    else:
        while number <= num:
            factorial = factorial * number
            number += 1
    return factorial

print(find_factorial(5))

def is_sum_squar_pyramid_number(x):
    if x <= 0:
        return False
    current_sum = 0
    n = 1
    count = 0
    while current_sum < x:
        square = n * n
        current_sum += square        
        if current_sum == x:
            return True
        n += 1
    return False

print(is_sum_squar_pyramid_number(55))


    
    
    




    


