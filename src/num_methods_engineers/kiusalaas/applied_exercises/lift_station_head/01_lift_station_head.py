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
    SUMMARY.

    Parameters
    ----------
    h_static : float
        The elevation at which the system starts, expressed in feet.
    k : float
        A coeffiecient that represents the system resistance, expressed as
        length per units of flow.
    q : list[float]
        The system flowrates, expressed as gallons per minute (gpm).

    Returns
    -------
    dict[float, float]
        A dictionary of key values, the provided flowrates.  The values
        are the total system head (ft), which are associated with the flow.
    
    Raises
    ------
    
    """
    
    pass
    
    

