"""
    Week 3 Assignment
    Sachin Karki
    Satish Penmatsa
    2025 Fall - Algorithms and Data Structures (MSCS-532-M80) - Full Term
    University of the Cumberland – Kentucky
"""

import sys
import time
import random

sys.setrecursionlimit(100000) # Need this for limiting recursion

def quicksort_random(a):
    if len(a) < 2:
        return a
    p = a[random.randrange(len(a))]
    left = [x for x in a if x < p]
    mid  = [x for x in a if x == p]
    right = [x for x in a if x > p]
    return quicksort_random(left) + mid + quicksort_random(right)

def quicksort_deterministic(a):
    if len(a) < 2:
        return a
    p = a[0]
    left = [x for x in a if x < p]
    mid  = [x for x in a if x == p]
    right = [x for x in a if x > p]
    return quicksort_deterministic(left) + mid + quicksort_deterministic(right)

# Test arrays
n = 10000
random_arrays = [random.randint(0, 10000) for _ in range(n)]
sorted_arrays = list(range(n))
reversed_arrays = list(range(n, 0, -1))

print("\nRandom array:")
time_1 = time.time(); quicksort_random(random_arrays); print("Randomized:", time.time() - time_1)
time_2 = time.time(); quicksort_deterministic(random_arrays); print("Deterministic:", time.time() - time_2)

print("\nSorted array:")
time_1 = time.time(); quicksort_random(sorted_arrays); print("Randomized:", time.time() - time_1)
time_2 = time.time(); quicksort_deterministic(sorted_arrays); print("Deterministic:", time.time() - time_2)

print("\nReverse array:")
time_1 = time.time(); quicksort_random(reversed_arrays); print("Randomized:", time.time() - time_1)
time_2 = time.time(); quicksort_deterministic(reversed_arrays); print("Deterministic:", time.time() - time_2)