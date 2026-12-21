#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Dec 20 22:26:46 2026

@author: brice-nelson
-----------------------------------
Numpy Praciice
Section 1.5, page 20
"""

# %% Import Libraries
import numpy as np

# %% Practice

# Create a 1_Dimensional Array
arr_01 = np.array([25,46,25.2,68])
print (f'A one-dimensional array: {arr_01}')
print('='* 40)

# Create a 2-Dimensional Array
arr_02 = np.array([[5, 125, 56.4, 89], 
                   [45, 12, 65, 75]])
print(f'A two dimensional array: {arr_02}')
print('=' * 40)

# Use of the arange function
# arange is the equivalent of range(), except it returns within an array
# arange(start, stop, step)
print(np.arange(2, 10, 2))
print('=' * 40)

# creating arrays with ones and zeros
# zeros((dim_01, dim_02), type)
# ones((dim_01, dim_02), type)
print(np.zeros(3), int)
print("")
print(np.ones((3,3)), float) # Note: for 2-D or greater, double brackets
print('=' * 40)

# Accessing and Changing Array Elements
"""
if 'a' is a rank-2 array, then a[i,j] access the element in row 'i' and
column 'j', whereas a[i] refers to row 'i'.  The elements of an array can 
be changed by assignment as follows.
"""

a = np.zeros((3,3), int)
print("Accessing and changing array elements")
print(a)
print("")
a[0] = [2,3,2] # Change a row
a[1,1] = 5 # Change an element
a[2, 0 : 2] = [8, -3]  # Change part of a row
print("After modifications to Array 'a':")
print(a)
print('=' * 40)
print("")

# Operations on Arrays
"""
Arithmetic operators work differently on arrays than they do on tuples
and lists.  The operation is broadcast to all the elements of the array; 
that is, the operation is applied to each element in the array.
"""
b = np.array([0.0, 4.0, 9.0, 16.0])
print("Array 'b', unmodified:")
print(b)
print("")

print("Array 'b' divided by 16.0:")
print(b/16.0)
print("")

print("Array'b' subtracting 4.5")
print(b - 4.5)
print('=' * 40)
