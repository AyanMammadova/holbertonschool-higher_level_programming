#!/usr/bin/python3
def uppercase(word):
    word_list = word.split()
    new_list = []
    for i in word_list:
        if ord(i[0]) >= 97 and ord(i[0]) <= 122:
            new_list.append(chr(ord(i[0]) - 32) + i[1:])
        else:
            new_list.append(i)
    print(" ".join(new_list))


uppercase("Holberton School, 98 battery street")
