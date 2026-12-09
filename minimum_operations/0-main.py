#!/usr/bin/python3
"""Test the minOperations function."""

minOperations = __import__('0-minoperations').minOperations

for n in [4, 9, 12, 13, 1, 0]:
    print("Min operations for {}: {}".format(n, minOperations(n)))
