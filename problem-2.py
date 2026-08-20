#!/usr/bin/env python3

def fibonacci_even(n):
    a, b = 1, 2
    total_even = 0
    while a <= n:
        if a % 2 == 0:
            total_even += a
        a, b = b, a + b
    return total_even

print(fibonacci_even(4000000))