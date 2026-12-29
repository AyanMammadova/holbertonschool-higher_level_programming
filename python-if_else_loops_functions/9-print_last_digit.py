#!/usr/bin/python3
def print_last_digit(number):
    if number > 0:
        return number % 10
    else:
        return (0 - number) % 10


r = print_last_digit(-1024)
print(r)
