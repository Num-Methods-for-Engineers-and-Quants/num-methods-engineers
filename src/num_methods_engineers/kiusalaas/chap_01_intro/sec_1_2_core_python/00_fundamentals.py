#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Dec  6 02:43:46 2026

@author: brice-nelson
"""

# %% Strings

# Split command

string = "Selena Gomez is a hottie"
selena = string.split() # Space is the delimiter

print(selena)

s2 = "1,2,3" # comma is just another string when using split.
print(f'string2: \n{s2.split()}')


# %% Tuples

rec = ('Smith', 'John', (6,23,1976))  # This is a tuple

# Unpacking the tuple
last_name, first_name, birthdate = rec

print("")
print(first_name)


# function example

def calculate_statistics(data: list[int | float]) -> tuple[int | float,...]:
    """
    Read a list and calculate descriptive statistics.

    Parameters
    ----------
    data : list[float]
        List containing numbers as floats.

    Returns
    -------
    tuple[float,...]
        Return a tuple with the statistics.
    
    Raises
    ------
    TypeError:
        If the argument is not a list.
        If the values within the list are not numerical values.
    ValueError: 
        If the argument does not contain values.
    """
    # error handling
    if not isinstance(data,list):
        raise TypeError("data type must be a list")
    if not data:
        raise ValueError("data list must contain values")
            
    # initialization
    total = 0
    maximum = data[0]
    minimum = data[0]
    
    # logical iteration
    for num in data:
        # validation
        
        if not isinstance(num, (float, int)):
            raise TypeError("List must contain integer or float values")

        # logic
        total = total + num
        if num > maximum:
            maximum = num 
        if num < minimum:
            minimum = num
        
    mean = total / len(data)
    
    return maximum, minimum, mean

# unpacking essentially assigns variables to returns.
# maximum, minimum, mean = calculate_statistics(data)

# This assigns the three as separate variables, but they can be overwritten if duplicated later in the program.


    
