#!/usr/bin/python3
def uppercase(word):
    new_list = []
    for i in word:
        if ord(i[0]) >= 97 and ord(i[0]) <= 122:
            new_list.append(chr(ord(i) - 32))
        else:
            new_list.append(i)
    print("{}".format("".join(new_list)))
