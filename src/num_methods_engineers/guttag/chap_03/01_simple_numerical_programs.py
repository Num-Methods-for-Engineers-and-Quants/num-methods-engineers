#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec 22 18:53:07 2026

@author: brice-nelson
-----------------------------------
Simple Programs Included:
    1. Find the cube root of a perfect cube
    2. Max value while loop
    3. Determine if a number is prime
"""

# %% 1. Find the cube root of a perfect cube
def find_cube_root(num: int) -> str:
    """
    Calculates the root of a perfect cube.

    Parameters
    ----------
    num : int
        Integer to be used to determine the perfect cubed root.

    Returns
    -------
    str
        Statement identifying the cubed root.
    
    Raises
    ------
    TypeError
        Num must be an integer.
    ValueError
        Num must be a perfect cube.
    """
    # Validation
    if not isinstance(num, int):
        raise TypeError(f'{num} must be an integer.')
        
    # initial variables
    ans = 0
    
    # Exhaustive Enumeration (Logic)
    while ans**3 < abs(num):
        ans += 1
    
    # validation
    if ans**3 != abs(num):
        raise ValueError(
            f"{num} is not a perfect cube and has no integer number solution")
    
    # return solution
    if num < 0:
        ans = -ans
    ans_statement = f'Cube root of {num} is {ans}'
    return ans_statement
        
        
# %% 2. Max value while loop

"""
max_val = int(input('Enter a positive integer: '))
i = 0
while i < max_val:
    i += 1
print(i)    
"""

# %% 3. Determine if number is a prime number

def check_prime_smallest_divisor(num: int) -> bool | tuple[bool, int]:
    """
    Determines whether an integer is prime.

    Parameters
    ----------
    num : int
        Integer to be evaluated for primality.

    Returns
    -------
    bool
        True when the parameter is a prime number.  
    tuple [bool, int]
        Boolean: False when the parameter is not a prime number.    
        Integer: Returns the smallest nontrivial positive divisor.
    
    Raises
    ------
    TypeError
        If the parameter is not an integer.
    ValueError
        If the parameter is negative.
        If the parameter is zero (0).
        If the parameter is one (1).
        
    Notes
    -----
    - A prime number is a positive integer greater than one (1) that has
    exactly two (2) distinct positive divisors: 1 and itself.
    - This function uses the exhaustive enumeration algorithm 
    """
    # Validation
    if not isinstance(num, int):
        raise TypeError("Parameter must be an integer value.")
    if num < 0:
        raise ValueError("Parameter must be nonnegative.")
    if num == 1 or num == 0:
        raise ValueError(
            'Prime numbers are defined as positive integers greater than 1.')
    
    # exhaustive enumeration
    smallest_divisor = None
    
    for guess in range(2, num):
        if num % guess == 0:
            smallest_divisor = guess
            break
        
    if smallest_divisor is not None:
        return False, smallest_divisor
    
    else:
        return True

    
        
    

