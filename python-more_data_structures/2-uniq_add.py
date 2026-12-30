#!/usr/bin/python3


def uniq_add(my_list=[]):
    result = 0
    uniques = []

    for i in my_list:
        if i not in uniques:
            uniques.append(i)
            result += i

    return result
