# Exercise 01: Lift Station System Head

**Difficulty:** Beginner\
**Estimated time:** 5--10 minutes\
**Concepts:** Lambda expressions, multiple arguments, function evaluation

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

Write a regular function named `system_head` using `def` that accepts three arguments: `h_static`, `k`, and `q`. The function should calculate and return the total system head. As an optional syntax experiment, implement the calculation using a lambda inside the function, then compare it with a direct return expression.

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

# %% System Head Function
# Define your system_head function here.

# %% Evaluate System Head
# Calculate the system head at each flow rate.
```

The objective is to translate a mathematical expression into a reusable function. No additional libraries are required for this part.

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

Create a regular function named `pump_head` that accepts only one argument, `q`.

Evaluate both expressions at 1,000 gpm and determine whether the pump produces sufficient head to overcome the system resistance at that flow rate.

## 6. Connection to Numerical Methods

The pump and system curves can be combined into a residual function:

$$f(Q) = H_{\text{pump}}(Q) - H_{\text{system}}(Q)$$

The pump operating point occurs when:

$$f(Q) = 0$$

Methods such as bisection, Newton-Raphson, and the secant method can be used to solve this equation. Lambda expressions provide a convenient way to define mathematical functions that can be passed into numerical solvers.

## 7. Python Style Note

A lambda expression creates an anonymous function using a single expression, whose result is returned automatically. Although assigning a lambda to a variable is useful for this exercise, conventional Python style (PEP 8) generally prefers `def` for named, reusable functions. Lambda expressions are particularly useful when passing short functions directly into other functions.

The focus is function evaluation and using lambda expressions as callable arguments, not implementing a numerical solver.

## 8. Part B --- Pump Operating Point Using an Inline Lambda

### Objective

Create a regular function named `operating_point` that uses an inline lambda expression internally to find the intersection of the pump and system curves. Reuse the `system_head` and `pump_head` functions from the earlier sections.

### Mathematical model

$$f(Q) = (120 - 0.00002Q^2) - (25 + 0.00004Q^2)$$

Find the flow rate for which $f(Q)=0$ using `scipy.optimize.brentq`. The solver evaluates the supplied callable repeatedly within a bracket to locate a root.

### Implementation criteria

-   Define `operating_point(h_static, k, q_min, q_max)` using `def`.
-   Use an inline lambda accepting one argument, `q`, inside the call to `brentq`.
-   Within the lambda, call `pump_head(q)` and `system_head(h_static, k, q)` to calculate their difference.
-   Do not assign the lambda to a separate variable.
-   Use a search bracket of 0 to 2,000 gpm. The residual changes sign across this bracket.
-   Return the operating flow rate from the regular function.
-   Evaluate both head functions at the resulting flow and verify that their difference is approximately zero.
-   Add type hints and a short docstring to the regular functions.

### Starter code

``` python
# %% Imports
from scipy.optimize import brentq

# %% Operating Point Function
def operating_point(
    h_static: float,
    k: float,
    q_min: float,
    q_max: float
) -> float:
    # Implement brentq with an inline lambda here.
    ...

# %% Evaluate Operating Point
q = operating_point(25.0, 0.00004, 0.0, 2000.0)
# Calculate pump head, system head, and residual.
```

### Verification results

  Parameter                Expected result
  ---------------------- -----------------
  Operating flow (gpm)            1,258.31
  System head (ft)                   88.33
  Pump head (ft)                     88.33
  Residual (ft)            Approximately 0

### Reflection

-   Why does `brentq` need a callable rather than an already calculated head difference?
-   Why does the lambda accept only `q` even though `system_head` accepts three arguments?
-   How does the lambda access `h_static` and `k` from the enclosing function?
-   Could a nested regular function replace the lambda? What would be the trade-off?

The lambda inside `operating_point` is useful because it adapts the existing functions into a single-variable callable for the solver. A lambda inside `system_head` is also valid, but is redundant for this simple calculation. Both approaches are worth comparing as a learning exercise.

## Verification Tests

### 1. Valid Input Tests

Verify that the `system_head()` function correctly calculates the total
system head for a range of valid hydraulic conditions.

| Test ID | Static Head (ft) | Resistance Coefficient | Flow Rates (gpm) | Expected Result | Completed |
| --- | ---: | ---: | --- | --- | :---: |
| VT-01 | 25 | 0.00004 | `[0]` | `{0: 25.0}` | [x] |
| VT-02 | 25 | 0.00004 | `[500, 1000]` | `{500: 35.0, 1000: 65.0}` | [x] |
| VT-03 | 25 | 0.00004 | `[500, 750, 1000, 1250, 1500]` | `{500: 35.0, 750: 47.5, 1000: 65.0, 1250: 87.5, 1500: 115.0}` | [x] |
| VT-04 | 25 | 0 | `[500, 1000]` | `{500: 25.0, 1000: 25.0}` | [x] |
| VT-05 | -10 | 0.00004 | `[1000]` | `{1000: 30.0}` | [x] |
| VT-06 | 0 | 0.00004 | `[1000]` | `{1000: 40.0}` | [x] |

#### Test Commands

Execute each command individually in the Spyder IPython console.
Compare the returned dictionary against the expected result before
marking the test as completed.

**VT-01 — Zero flow rate**

```python
system_head(25, 0.00004, [0])
```

**VT-02 — Multiple flow rates**

```python
system_head(25, 0.00004, [500, 1000])
```

**VT-03 — Complete system curve**

```python
system_head(25, 0.00004, [500, 750, 1000, 1250, 1500])
```

**VT-04 — Zero system resistance**

```python
system_head(25, 0, [500, 1000])
```

**VT-05 — Negative static head**

```python
system_head(-10, 0.00004, [1000])
```

**VT-06 — Zero static head**

```python
system_head(0, 0.00004, [1000])
```

---

### 2. Invalid Input Tests

Verify that the function raises the appropriate exceptions when
invalid parameters are provided.

| Test ID | Static Head | Resistance Coefficient | Flow Rates | Expected Exception | Completed |
| --- | --- | --- | --- | --- | :---: |
| VT-07 | 25 | -0.00004 | `[500]` | `ValueError` | [x] |
| VT-08 | 25 | 0.00004 | `[-500]` | `ValueError` | [x] |
| VT-09 | 25 | 0.00004 | `[]` | `ValueError` | [x] |
| VT-10 | 25 | 0.00004 | `["500"]` | `TypeError` | [x] |
| VT-11 | `"25"` | 0.00004 | `[500]` | `TypeError` | [x] |
| VT-12 | 25 | `"0.00004"` | `[500]` | `TypeError` | [x] |
| VT-13 | 25 | 0.00004 | `500` | `TypeError` | [x] |
| VT-14 | 25 | 0.00004 | `[500, "1000"]` | `TypeError` | [x] |
| VT-15 | 25 | 0.00004 | `[500, -1000]` | `ValueError` | [x] |

#### Test Commands

Execute each command individually in the Spyder IPython console.
An exception is the expected behavior for these tests.

Verify that both the exception type and the associated error message
are appropriate before marking the test as completed.

**VT-07 — Negative system resistance**

```python
system_head(25, -0.00004, [500])
```

Expected exception: `ValueError`

**VT-08 — Negative flow rate**

```python
system_head(25, 0.00004, [-500])
```

Expected exception: `ValueError`

**VT-09 — Empty flow rate list**

```python
system_head(25, 0.00004, [])
```

Expected exception: `ValueError`

**VT-10 — Nonnumeric flow rate**

```python
system_head(25, 0.00004, ["500"])
```

Expected exception: `TypeError`

**VT-11 — Nonnumeric static head**

```python
system_head("25", 0.00004, [500])
```

Expected exception: `TypeError`

**VT-12 — Nonnumeric resistance coefficient**

```python
system_head(25, "0.00004", [500])
```

Expected exception: `TypeError`

**VT-13 — Flow rate provided as a scalar instead of a list**

```python
system_head(25, 0.00004, 500)
```

Expected exception: `TypeError`

**VT-14 — Mixed numeric and nonnumeric flow rates**

```python
system_head(25, 0.00004, [500, "1000"])
```

Expected exception: `TypeError`

**VT-15 — Mixed positive and negative flow rates**

```python
system_head(25, 0.00004, [500, -1000])
```

Expected exception: `ValueError`

### 3. Hydraulic Verification Criteria

The calculated results should satisfy the following hydraulic
relationships:

- At zero flow, the total system head equals the static head.
- At zero system resistance, the total system head remains constant
  regardless of flow rate.
- Negative static head is permitted.
- Negative system resistance is not permitted.
- Negative flow rates are outside the scope of this model.
- For a positive resistance coefficient, system head increases
  quadratically with flow rate.
- Doubling the flow rate quadruples the friction head, not the
  total system head.

### 4. Numerical Accuracy

Floating-point calculations may introduce small rounding errors.
Use `math.isclose()` to compare calculated values against expected
results.

Recommended tolerances:

| Parameter | Value |
| --- | ---: |
| Relative tolerance (`rel_tol`) | `1e-9` |
| Absolute tolerance (`abs_tol`) | `1e-9` |

Example:

```python
from math import isclose

assert isclose(
    calculated_value,
    expected_value,
    rel_tol=1e-9,
    abs_tol=1e-9
)
```

### 5. Acceptance Criteria

The function is considered successfully implemented when:

- [x] All valid input tests produce the expected results.
- [x] All invalid input tests raise the appropriate exceptions.
- [x] All calculated results satisfy the hydraulic relationships.
- [x] The returned object is a dictionary.
- [x] Each dictionary key represents a provided flow rate.
- [x] Each dictionary value represents the corresponding system head.
- [x] The function uses an inline lambda expression with `map()`.
- [x] The function uses `zip()` to associate flow rates with system heads.
- [x] Calculated values satisfy the specified numerical tolerances.
- [x] The implementation is consistent with the function docstring.
