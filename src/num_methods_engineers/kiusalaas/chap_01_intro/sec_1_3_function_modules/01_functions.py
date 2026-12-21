#!/usr/bin/env python3
"""
Created on Sat Nov 28 17:46:25 2026

@author: brice-nelson
-----------------------------------
Concepts: Functions and Modules, page 16
"""

from collections.abc import Callable

import sympy as sp


def create_function(
        expression: str, 
        variable: str) -> Callable[[float], float]:
    """
    Convert a mathematical expression into a callable Python
    function.

    Parameters
    ----------
    expression : str
        Mathematical expression to be evaluated.
    variable : str
        Independent variable in the mathematical expression.

    Returns
    -------
    Callable[[float], float]
        Function that accepts a numerical argument and returns
        the evaluated mathematical expression.
    """

    symbol = sp.Symbol(variable)
    symbolic_expression = sp.sympify(expression)

    function = sp.lambdify(symbol, symbolic_expression, modules="math")

    return function


def derivatives(
    function: Callable[[float], float], 
    x: float, h: float = 0.0001) -> tuple[float, float]:
    """
    Approximate the first and second derivatives of a mathematical
    function using the central finite difference method.

    Parameters
    ----------
    function : Callable[[float], float]
        Callable mathematical function to differentiate.
    x : float
        Value of the independent variable at which the derivatives
        are evaluated.
    h : float, optional
        Positive step size. Default is 0.0001.

    Returns
    -------
    first_derivative : float
        Numerical approximation of the first derivative at x.
    second_derivative : float
        Numerical approximation of the second derivative at x.

    Raises
    ------
    TypeError
        If the supplied function is not callable.
    ValueError
        If the step size is not positive.
    """

    if not callable(function):
        raise TypeError("The supplied function must be callable.")

    if h <= 0:
        raise ValueError("Step size must be greater than zero.")

    # Establish evaluation points.
    x_forward = x + h
    x_center = x
    x_backward = x - h

    # Evaluate the mathematical function.
    f_forward = function(x_forward)
    f_center = function(x_center)
    f_backward = function(x_backward)

    # Calculate the first derivative.
    first_derivative = (f_forward - f_backward) / (2 * h)

    # Calculate the second derivative.
    second_derivative = (f_forward - 2 * f_center + f_backward) / h**2

    return first_derivative, second_derivative


if __name__ == "__main__":

    expression = "3*x**3 + 5*x**2 + 2*x - 25"
    variable = "x"
    x = 5.0
    h = 0.0001

    function = create_function(expression, variable)

    first, second = derivatives(function, x, h)

    print("")
    print(f"Expression: {expression}")
    print(f"Evaluation point: {x}")
    print(f"First derivative: {first:.6f}")
    print(f"Second derivative: {second:.6f}")
