#!/usr/bin/env python3
"""
Created on Mon Nov 30 01:10:25 2026.

@author: brice-nelson
-------------------------------------

Title: Quadratic Root Algorithm
Author: Brice Nelson, PE
Date: November 30, 2026
Reference: Numerical Methods for Engineers and Scientists, by Gilat, Subramaniam

1. PROBLEM STATEMENT
--------------------
Description:
    Algorithm for solving real roots of a quadratic equation.

Objective:
    Identify the equation roots via quadratic equation.

Known Variables:
    - Variable: Constants a, b, c
    - Value: ax^2 + bx + c
    - Units: None

Unknown Variables:
    - Equation roots

Initial Conditions:
    - Equation format: ax^2 + bx + c = 0

Boundary Conditions:
    -

Constraints:
    -


2. FORMULATION OF THE SOLUTION
------------------------------
Physical Laws:
    Identify the physical principles governing the problem.

Assumptions:
    -

Governing Equations:
    - Equation format: ax^2 + bx + c = 0        (equation 1.17)
    - Discriminant: D = b^2 - 4ac               (equation 1.18)
    - x_1 = (- b + sqrt(b^2 - 4ac)) / (2a)      (equation 1.19)
    - x_2 = (- b - sqrt(b^2 - 4ac)) / (2a)      (equation 1.19)
    - x_1 = -b / 2a                             (equation 1.20)
    - if D > 0, calculate the two roots using (equation 1.19)
    - if D = 0, calculate the single root using (equation 1.20)
    - if D < 0, display the message: "The equation has no real roots."

Variable Definitions:
    -

Simplifications:
    Identify any simplifications necessary to obtain
    an analytical or numerical solution.

Solution Approach:
    Analytical - use of sympy.
    numerical - numerical algorithm.


3. PROGRAMMING (NUMERICAL SOLUTION)
-----------------------------------
Numerical Method:
    - Use sympy to transpose symbolic equation to numeric values.
    - Create function to determine discriminant
    - Create functions to mathematically calculate roots based on value of
    discriminant.

Method Selection:
    Explain why the method was selected, considering
    accuracy, computational time, and complexity.

Algorithm:
    1. Accept coefficients a, b, and c.
    2. Verify that coefficient a is nonzero.
    3. Calculate the discriminant.
    4. Evaluate the discriminant:
        a. D < 0: Raise ValueError.
        b. D = 0: Calculate and return the repeated root.
        c. D > 0: Calculate and return both real roots.
    5. Return the calculated roots as a tuple.

Inputs:
    - Coefficients a, b, & c

Expected Outputs:
    - roots x_1 and x_2
    - Undefined

Computational Limitations:
    - If discriminant is less than zero, then the roots are undefined.


4. INTERPRETATION OF THE SOLUTION
--------------------------------
Results:
    -

Verification:
    Compare the numerical results against analytical
    solutions, known results, or alternative methods.

Error Analysis:
    Identify potential sources of numerical error.

Sensitivity Analysis:
    Examine how changes in initial conditions,
    boundary conditions, or numerical methods
    affect the solution.

Physical Interpretation:
    Explain what the results mean in the context
    of the original problem.

Limitations:
    -

Conclusion:
    -
"""

# =============================================
# Script Organization | Separator
# =============================================

# %% Imports
import sympy as sp

# %% Constants and Input Parameters


# %% Governing Equations

# %% Numerical Method

def calculate_roots(
    a: float,
    b: float,
    c: float,
) -> tuple[float, ...]:
    """
    Calculates roots of a quadratic expression.

    Parameters
    ----------
    a : float
        Constant on the x^2 variable.
    b : float
        Constant on the x variable.
    c : float
        Stand alone constant.

    Returns
    -------
    tuple[float, ...]
        One root if the discriminant is zero or two distinct
        roots if the discriminant is positive.
    
    Raises
    ------
    ValueError
        If a is zero or the discriminant is negative.
    """
    
    # Validate quadratic coefficient
    if a == 0:
        raise ValueError("Coefficient a must be nonzero.")

    # Calculate discriminant
    discriminant = b**2 - 4 * a * c

    # Validate discriminant
    if discriminant < 0:
        raise ValueError("The equation has no real roots.")
    
    # Calculate repeated root
    if discriminant == 0:
        single_root = -b / (2 * a)
        return (single_root,)

    # Calculate two distinct roots    
    x_1 = (- b + (discriminant)**0.5) / (2 * a)
    x_2 = (- b - (discriminant)**0.5) / (2 * a)
    
    return x_1, x_2
    
    

# %% Execute Solution

# %% Verification and Error Analysis

def quadratic_root_verify(
    a: float,
    b: float,
    c: float,
) -> tuple[list[sp.Expr], tuple[float, ...]]:
    """
    Calculate analytical and computational roots for comparison.

    Parameters
    ----------
    a : float
        Coefficient of the quadratic term.
    b : float
        Coefficient of the linear term.
    c : float
        Constant term.

    Returns
    -------
    analytical_roots : list[sp.Expr]
        Analytical roots calculated using SymPy.
    computed_roots : tuple[float, ...]
        Real roots calculated using the quadratic root algorithm.

    Raises
    ------
    ValueError
        If a is zero or the discriminant is negative.
    """
    # Validate quadratic coefficient
    if a == 0:
        raise ValueError("Coefficient a must be nonzero.")

    # Calculate discriminant
    discriminant = b**2 - 4 * a * c

    # Validate discriminant
    if discriminant < 0:
        raise ValueError("The equation has no real roots.")
    
    # Verification
    x = sp.Symbol("x")

    equation = a * x**2 + b * x + c

    analytical_roots = sp.solve(equation, x)
    computed_roots = calculate_roots(a, b, c)

    print(f"Analytical roots: {analytical_roots}")
    print(f"Computed roots: {computed_roots}")

    return analytical_roots, computed_roots

# %% Visualization

# %% Results
