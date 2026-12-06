# Python Exercise — Wastewater Wet Well Filling

**Difficulty:** Beginner  
**Estimated time:** 15–25 minutes  
**Primary concept:** `while` loops  
**Application:** Wastewater engineering and numerical simulation

## 1. Problem Statement

A wastewater lift station receives a constant influent flow. The pump is initially off, allowing the wastewater level within the wet well to rise.

Develop a Python function that determines how long it takes for the wastewater level to reach the pump activation depth using a `while` loop.

## 2. Design Parameters

| Parameter | Variable | Value | Units |
| --- | --- | ---: | --- |
| Wet well diameter | $D$ | 8.0 | ft |
| Initial water depth | $h_0$ | 2.0 | ft |
| Pump activation depth | $h_p$ | 6.0 | ft |
| Influent flow rate | $Q$ | 0.75 | ft³/s |
| Time step | $\Delta t$ | 1.0 | s |

### 2.1 Assumptions

- The wet well is cylindrical.
- The influent flow rate is constant.
- No wastewater is discharged during filling.
- The cross-sectional area remains constant.

## 3. Mathematical Formulation

### 3.1 Cross-sectional area

$$
A = \frac{\pi D^2}{4}
$$

### 3.2 Volume entering during each time step

$$
\Delta V = Q\Delta t
$$

### 3.3 Change in water depth

$$
\Delta h = \frac{\Delta V}{A}
$$

### 3.4 Updated water depth

$$
h_{n+1} = h_n + \Delta h
$$

### 3.5 Updated elapsed time

$$
t_{n+1} = t_n + \Delta t
$$

## 4. Conceptual Wet Well

```text
       Influent (Q = 0.75 ft³/s)
                ↓
       |                 |
       |-----------------|  Pump ON: 6 ft
       |                 |
       |        ↑        |
       |~~~~~~~~~~~~~~~~~|  Initial depth: 2 ft
       |~~~~~~~~~~~~~~~~~|
       +-----------------+  Bottom: 0 ft
       |<----- 8 ft ---->|
```

*Conceptual cross-section, not to scale.*

## 5. Programming Requirements

Develop a function named `calculate_fill_time` that:

1. Accepts the five design parameters as a dictionary.
2. Calculates the wet well cross-sectional area.
3. Initializes the elapsed time and current water depth.
4. Uses a `while` loop to calculate the increase in depth, update the current depth, and increment elapsed time.
5. Terminates when the pump activation depth is reached or exceeded.
6. Returns the elapsed time and final water depth as a dictionary.

Use appropriate type hints, a NumPy-style docstring, and basic input validation. Ensure the diameter, influent flow rate and time step are positive to prevent invalid calculations or a nonterminating filling simulation. Require nonnegative depths.

## 6. Expected Results

| Calculated parameter | Expected result |
| --- | ---: |
| Cross-sectional area | 50.2655 ft² |
| Depth increase per iteration | 0.014921 ft |
| Number of iterations | 269 |
| Elapsed time | 269 seconds |
| Final water depth | 6.0137 ft |

## 7. Analytical Verification

Independently verify the numerical result using the analytical solution:

$$
t = \frac{A(h_p-h_0)}{Q}
$$

The analytical filling time is approximately:

$$
\boxed{t = 268.0826\text{ seconds}}
$$

The numerical result is slightly greater because the loop advances in discrete one-second increments.

## 8. Optional Numerical Investigation

Repeat the simulation using different time steps.

| Time step (s) | Calculated time (s) | Absolute error (s) |
| ---: | ---: | ---: |
| 10.0 | | |
| 5.0 | | |
| 1.0 | | |
| 0.1 | | |
| 0.01 | | |

Calculate the absolute error using:

$$
E_{abs} = |t_{numerical} - t_{analytical}|
$$

Observe how the time step affects the accuracy of the calculated pump activation time.

## 9. Completion Checklist

- [ ] Define function and type annotations.
- [ ] Write NumPy-style docstring.
- [ ] Implement input validation.
- [ ] Calculate cross-sectional area.
- [ ] Initialize simulation variables.
- [ ] Implement `while` loop.
- [ ] Return results as a dictionary.
- [ ] Verify against analytical solution.
- [ ] Investigate time-step sensitivity (optional).

## 10. Learning Objective

Unlike a `for` loop over a known collection, a `while` loop can continue until a physical condition is satisfied. This exercise introduces time-stepping simulation, condition-based termination, and analytical verification of numerical results.

The Python solution is intentionally omitted to encourage independent algorithm development.
