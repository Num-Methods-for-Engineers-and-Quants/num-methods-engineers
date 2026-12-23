#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec 22 23:56:13 2026

@author: brice-nelson
"""



# Find the cube root of a perfect cube

x = int(input('Enter an integer: '))
ans = 0
while ans**3 < abs(x):
    ans += 1
if ans**3 != abs(x):
    print(f'{x}, is not a perfect cube')
else:
    if x< 0:
        ans = -1 * ans
    print(f'Cube root of {x}, is {ans}')
