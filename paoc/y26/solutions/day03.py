#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""AoC 26 Day 3 - Foggy Forest"""

from paoc.helper import get_input, print_summary

import numpy as np

def p1() -> int:
    arr = np.array([list(row) for row in get_input(3)])
    assert (l:=arr.shape[0]) == arr.shape[1], "map not a square"
    squares_found = 0
    for i in range(l-1):
        for j in range(l-1):
            if arr[i,j] == '.':
                continue
            for d in range(1, l-max(i, j)):
                topright = i, j+d
                botright = i+d, j+d
                botleft = i+d, j
                if arr[topright] == arr[botright] == arr[botleft] == "#":
                    squares_found += 1
    return squares_found

def p2() -> int:
    arr = np.array([list(row) for row in get_input(3)])
    assert (l:=arr.shape[0]) == arr.shape[1], "map not a square"
    squares_found = 0
    for i in range(l-1):
        for j in range(l-1):
            if arr[i,j] == '.':
                continue
            for d in range(1, l-max(i, j)):
                for r in range(min(j+1, l-(i+d))):
                    topright = i+r, j+d
                    botright = i+d+r, j+d-r
                    botleft = i+d, j-r
                    if arr[topright] == arr[botright] == arr[botleft] == "#":
                        squares_found += 1
    return squares_found


if __name__ == '__main__':
    print_summary(__file__, p1, p2, 1)
