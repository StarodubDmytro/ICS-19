def divisors(number):
    for i in range(1, number + 1):
        if number % i == 0:
            print(i)

def digits(number):
    while number > 0:
        digit = number % 10
        print(digit)
        number = number // 10
