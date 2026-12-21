#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Dec 20 11:41:53 2026

@author: brice-nelson
------------------------------------
Full Exercise Documentation: 
    docs/02_applied_problems/kiusalaas/chap_01/sect_1_3/
    01_lambda_lift_station_system_head_revised.md
"""

# %% System Parameters
h_static = 25.0
k = 0.00004

# %% Functions

def system_head(
    h_static: float,
    k: float,
    q: list[float]
) -> dict[float, float]:
    """
    Calculates a system head based upon provided parameters.

    Parameters
    ----------
    h_static : float
        Static head is the difference in hydraulic head under static
        conditions, not the starting elevation of the system.
    k : float
        System resistance coefficient, expressed in feet per square
        of gallons per minute (ft/(gpm)^2).
    q : list[float]
        The system contains pumping flow rates at which the system head
        will be evaluated, expressed as gallons per minute (gpm).

    Returns
    -------
    dict[float, float]
        A dictionary of key values, the provided system flow rates.  
        The values are the calculated total system head (ft), which are
        associated with the given flow rates.
    
    Raises
    ------
    TypeError
        If the static head or resistance coefficient is not numeric,
        or if q is not a list of numeric values.
    ValueError
        If the resistance coefficient is negative, any flow rate
        is negative, or the list of flow rates is empty.

    Notes
    -----
    The model assumes that friction and minor losses are
    represented by a constant quadratic resistance coefficient.
    The model is limited to forward flow conditions.
    """
    
    # Validate parameter types
    if not isinstance(
            h_static, int | float ):
        raise TypeError("h_static must be an int or float.")
    if not isinstance(k, int | float):
        raise TypeError("k must be an int or float.")
    if not isinstance(q, list):
        raise TypeError("q must be a list.")

    # Validate parameter values
    if k < 0:
        raise ValueError(
            "System resistance coefficient, k, must be a nonnegative "
            "value"
            )
        
    # Check that q list is not empty
    if not q:
        raise ValueError("Flowrate must contain a list of values.")
        
    # Iterate through flowrate list for validation
    for num in q:
        # Check that q is numeric
        if not isinstance(num, int | float):
            raise TypeError(
                'All values in the flowrate list must be numeric')
        # Check that q is nonnegative
        if num < 0:
            raise ValueError("Flowrate must be nonnegative")       

    # Calculate system heads using map() and lambda
    head_system = map(lambda flow: h_static + k * flow**2, q)
    
    # Associate flow rates with system heads using zip()
    paired = zip(q, head_system)
    
    # Return dictionary
    return dict(paired)
    

