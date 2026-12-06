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
    "time_step_sec": 1.0,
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
        elasped time (float)
        final water depth (float)

    Assumptions
    -----------
    1. wet well is cylindrical.
    2. the influent rate is constant.
    3. no wastewater is discharged during filling.
    4. the cross-sectional area remains constant.
    """

    # calculations
    area_sf = np.pi * parameters["diameter_ft"] ** 2 / 4
    volume_per_step_ft3 = parameters["influent_flow_cfs"] * parameters["time_step_sec"]
    water_depth_change_ft = volume_per_step_ft3 / area_sf


results = calculate_fill_time(parameters)
