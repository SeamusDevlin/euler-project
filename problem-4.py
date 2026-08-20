#!/usr/bin/env python3

def largest_palindrome_product():
    max_palindrome = 0
    for i in range(999, 99, -1):
        for j in range(999, i - 1, -1):
            product = i * j
            
            if product <= max_palindrome:
                break
            
            if str(product) == str(product)[::-1]:
                max_palindrome = product
    return max_palindrome

print(largest_palindrome_product())