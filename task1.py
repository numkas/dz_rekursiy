def count_digit(number, digit):
    if number < 10:
        if number == digit:
            return 1
        else:
            return 0
    a = number % 10
    if a == digit:
        c = 1
    else:
        c = 0
    return c + count_digit(number // 10, digit)
print(count_digit(707170, 7))  
print(count_digit(12121, 1))   
print(count_digit(0, 0))       
print(count_digit(1234, 9))    