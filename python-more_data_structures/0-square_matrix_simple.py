#!/usr/bin/python3


def square_matrix_simple(matrix=[]):
    new_matrix = []

    for i in matrix:
        new_row = []

        for number in i:
            new_row.append(number**2)

        new_matrix.append(new_row)

    return new_matrix
