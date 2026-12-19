#!/usr/bin/python3
"""Module that calculates how much rainwater is retained between walls."""


def rain(walls):
    """Return the total units of rainwater retained by a list of walls.

    walls is a list of non-negative integers (wall heights, width 1).
    The ends of the list are not walls, so they hold no water.
    """
    if not walls:
        return 0

    left = 0
    right = len(walls) - 1
    left_max = 0
    right_max = 0
    total = 0

    while left < right:
        if walls[left] < walls[right]:
            if walls[left] >= left_max:
                left_max = walls[left]
            else:
                total += left_max - walls[left]
            left += 1
        else:
            if walls[right] >= right_max:
                right_max = walls[right]
            else:
                total += right_max - walls[right]
            right -= 1

    return total
