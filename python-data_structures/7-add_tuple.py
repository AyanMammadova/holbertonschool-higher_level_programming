#!/usr/bin/python3
def add_tuple(tuple_a=(), tuple_b=()):
    new = []
    new.append(tuple_b[0] + tuple_a[0])
    new.append(tuple_b[1] + tuple_a[1])
    print(tuple(new))
