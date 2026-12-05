#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""AoC 26 Day 2 - Fulminating Farmland"""

from paoc.helper import get_input, print_summary


def walk_instructions(program: str) -> int:
    waypoints = "roygbv"
    l = len(waypoints)
    position = 0
    for instruction in program:
        travel = waypoints.find(instruction) - position % l
        position += travel + int(travel < 1) * l
    return position

def optimize_instructions(program: str) -> str:
    optimized = ""
    for instruction in "rvbgyo":
        optimized += instruction * program.count(instruction)
    return optimized


def p1() -> int:
    return walk_instructions(get_input(2)[0])

def p2() -> int:
    return(walk_instructions(optimize_instructions(get_input(2)[0])))


if __name__ == '__main__':
    print_summary(__file__, p1, p2)
