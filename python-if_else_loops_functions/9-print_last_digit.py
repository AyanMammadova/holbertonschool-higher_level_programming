#!/usr/bin/python3
def print_last_digit(number):
    if number > 0:
        n = number % 10
        print(n)
        return n
    else:
        n = (0 - number) % 10
        print(n)
        return n
