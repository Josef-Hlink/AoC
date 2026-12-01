#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""AoC 26 Day 1 - Dusty Shed"""

from paoc.helper import get_input, print_summary
from collections import defaultdict
import math

def get_id_counts(lines: list[str]) -> dict[int, int]:
    id_counts = defaultdict(int)
    for id in map(int, lines):
        id_counts[id] += 1
    return id_counts


def sort_ids_by_count(id_counts: dict[int, int]) -> list[int]:
    return list(id for id, _ in list(sorted(id_counts.items(), key=lambda x: x[1])))


def p1() -> int:
    id_counts = get_id_counts(get_input(1))
    return math.prod(sort_ids_by_count(id_counts)[-3:])


def p2() -> int:
    id_counts = get_id_counts(get_input(1))
    return math.prod(sort_ids_by_count(id_counts)[:3])


if __name__ == '__main__':
    print_summary(__file__, p1, p2)
