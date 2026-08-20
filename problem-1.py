#!/usr/bin/env python3

def multiples_3and5(n):
    total = 0
    for i in range(n):
        if i % 3 == 0 or i % 5 == 0:
            total += i
    return total

print(multiples_3and5(1000))