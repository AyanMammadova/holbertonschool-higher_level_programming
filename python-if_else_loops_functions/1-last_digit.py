#!/usr/bin/python3
import random
number = random.randint(-10000, 10000)
n=number%10
# if int(str(number)[-1])==0:
#     n=0
# elif number>0:
#     n=int(str(number)[-1])
# else:
#     n=int("-"+str(number)[-1])

if n>5:
    print(f"Last digit of {number} is {n} and is greater than 5")
elif n==0:
    print(f"Last digit of {number} is {n} and is 0")
else:
    print(f"Last digit of {number} is {n} and is less than 6 and not 0")



