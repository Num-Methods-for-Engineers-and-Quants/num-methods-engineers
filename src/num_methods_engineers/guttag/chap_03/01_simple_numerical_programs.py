#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec 22 18:53:07 2026

@author: brice-nelson
-----------------------------------
Simple Programs Included:
    1. Find the cube root of a perfect cube
"""

# Find the cube root of a perfect cube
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
        
        
        




