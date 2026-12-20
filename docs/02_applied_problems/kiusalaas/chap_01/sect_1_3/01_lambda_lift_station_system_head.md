# Exercise 01: Lift Station System Head

**Difficulty:** Beginner\
**Estimated time:** 5--10 minutes\
**Concepts:** Lambda expressions, multiple arguments, function evaluation
**Lesson based upon:** Numerical Methods in Engineering with Python3 (Kiusalaas)
**Section:** Section 1.3, page 17

## 1. Engineering Background

A wastewater lift station pumps through a force main. For this simplified exercise, the system head is approximated by:

$$H_{\text{system}} = H_{\text{static}} + KQ^2$$

  Variable              Description                     Units
  --------------------- ------------------------------- -----------
  $H_{\text{system}}$   Total system head               ft
  $H_{\text{static}}$   Static head                     ft
  $K$                   System resistance coefficient   ft/(gpm)²
  $Q$                   Pumping flow rate               gpm

Assume a static head of 25 ft and a system resistance coefficient of 0.00004 ft/(gpm)². These are hypothetical parameters for a simplified quadratic system curve.

## 2. Problem Statement

Write a lambda expression named `system_head` that accepts three arguments: `h_static`, `k`, and `q`. The expression should calculate and return the total system head.

Evaluate the expression at the following pumping rates:

    Flow (gpm)   Calculated system head (ft)
  ------------ -----------------------------
           500                             ?
           750                             ?
         1,000                             ?
         1,250                             ?
         1,500                             ?

## 3. Starter Code

``` python
# %% System Parameters
h_static = 25.0
k = 0.00004

# %% Lambda Expression
# Write your lambda expression here.

# %% Evaluate System Head
# Calculate the system head at each flow rate.
```

The objective is to translate a mathematical expression into an anonymous function. No additional libraries are required.

## 4. Verification Results

Complete the exercise before consulting these results.

    Flow (gpm)   Expected system head (ft)
  ------------ ---------------------------
           500                        35.0
           750                        47.5
         1,000                        65.0
         1,250                        87.5
         1,500                       115.0

## 5. Optional Bonus Exercise

Assume the pump has the following hypothetical pump curve:

$$H_{\text{pump}} = 120 - 0.00002Q^2$$

Create a second lambda expression named `pump_head` that accepts only one argument, `q`.

Evaluate both expressions at 1,000 gpm and determine whether the pump produces sufficient head to overcome the system resistance at that flow rate.

## 6. Connection to Numerical Methods

The pump and system curves can be combined into a residual function:

$$f(Q) = H_{\text{pump}}(Q) - H_{\text{system}}(Q)$$

The pump operating point occurs when:

$$f(Q) = 0$$

Methods such as bisection, Newton-Raphson, and the secant method can be used to solve this equation. Lambda expressions provide a convenient way to define mathematical functions that can be passed into numerical solvers.

## 7. Python Style Note

A lambda expression creates an anonymous function using a single expression, whose result is returned automatically. Although assigning a lambda to a variable is useful for this exercise, conventional Python style (PEP 8) generally prefers `def` for named, reusable functions. Lambda expressions are particularly useful when passing short functions directly into other functions.

The focus of this exercise is lambda syntax and function evaluation, not implementing a numerical solver.
