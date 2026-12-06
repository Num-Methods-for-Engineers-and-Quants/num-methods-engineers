"""
Spyder Editor.

Created on Sun Dec  6 07:42:22 2026
@author: BRICE NELSON


Applied Exercise 01
-------------------

Wastewater Wetwell Exercise
    - While Loop
    - See docs/02_applied_problems/kiusalaas/chap_01/sect_1_2/01_while_loop_wet_well_exercise.md

Function
--------
Function to accept parameters as a dictionary
    - perform calculations
    - returns a dictionary

Input
-----
parameters = {
    "diameter_ft": 8.0,
    "initial_depth_ft": 2.0,
    "activation_depth_ft": 6.0,
    "influent_flow_cfs": 0.75,
    "time_step_sec": 1.0,
}

Output
------
results = {
    "cross_sectional_area_ft2": 50.2655,
    "volume_per_step_ft3": 0.75,
    "depth_increment_ft": 0.014921,
    "iterations": 269,
    "elapsed_time_sec": 269.0,
    "final_depth_ft": 6.0137,
}
"""

# %% imports
import numpy as np

# %% Parameters
parameters = {
    "diameter_ft": 8.0,
    "initial_depth_ft": 2.0,
    "activation_depth_ft": 6.0,
    "influent_flow_cfs": 0.75,
    "time_step_sec": 0.010,
}


# %%Function


def calculate_fill_time(
    parameters: dict[str, float],
) -> dict[str, float | int]:
    """
    Given design parameters, calculates wet well fill time and returns the final depth
    and elasped time to fill.

    Parameters
    ----------
    parameters : dict[str, float]
        Contains the design parameters:
            wet well diameter (float)
            initial water depth (float)
            pump activation depth (float)
            influent flow rate (float)
            time step (float)

    Returns
    -------
    dict[str, float | int]
        elapsed time (float)
        final water depth (float)
        iteration count (float)

    Assumptions
    -----------
    1. wet well is cylindrical.
    2. the influent rate is constant.
    3. no wastewater is discharged during filling.
    4. the cross-sectional area remains constant.
    """
    # validation
    # data structure type and values validation
    if not isinstance(parameters, dict):
        raise TypeError("Input must be a dictionary")
    if not parameters:
        raise ValueError("Input must contain values")
    # Parameter validation check
    if not "diameter_ft" in parameters:
        raise KeyError("Wet well diameter in ft must be present as'diameter_ft'")
    if not "initial_depth_ft" in parameters:
        raise KeyError("Initial depth in ft must be present as'initial_depth_ft'")
    if not "activation_depth_ft" in parameters:
        raise KeyError(
            "Pump activation depth in ft must be present as'activation_depth_ft'"
        )
    if not "influent_flow_cfs" in parameters:
        raise KeyError(
            "Influent flow rate in cfs must be present as'influent_flow_cfs'"
        )
    if not "time_step_sec" in parameters:
        raise KeyError("Time step in seconds must be present as'time_step_sec'")
    # Value Error for positive numbers
    if parameters["diameter_ft"] <= 0:
        raise ValueError("Wet well diameter must be positive")
    if parameters["influent_flow_cfs"] <= 0:
        raise ValueError("Influent flow must be a positive flow rate")

    # calculations
    area_sf = np.pi * parameters["diameter_ft"] ** 2 / 4
    volume_per_step_ft3 = parameters["influent_flow_cfs"] * parameters["time_step_sec"]
    water_depth_change_ft = volume_per_step_ft3 / area_sf

    # initial variables
    initial_wet_well_depth_ft = parameters["initial_depth_ft"]
    current_water_depth_ft = initial_wet_well_depth_ft
    elapsed_time_sec = 0.0
    iteration_count = 0.0
    pump_activation_depth_ft = parameters["activation_depth_ft"]
    time_step_sec = parameters["time_step_sec"]

    # while iteration
    while pump_activation_depth_ft > current_water_depth_ft:
        current_water_depth_ft = current_water_depth_ft + water_depth_change_ft
        elapsed_time_sec = elapsed_time_sec + time_step_sec
        iteration_count = iteration_count + 1

    output = {
        "final_water_depth_ft": current_water_depth_ft,
        "elapsed_time_sec": elapsed_time_sec,
        "number_of_iterations": iteration_count,
    }

    return output


results = calculate_fill_time(parameters)
print("")
print("inputs")
print(parameters)
print("-" * 40)
print("ouput")
print(results)
