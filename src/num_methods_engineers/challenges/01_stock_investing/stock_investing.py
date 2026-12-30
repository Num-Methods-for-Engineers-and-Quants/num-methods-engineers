#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Title: Stock Investing
Author: Brice Nelson
Date: December 30, 2026
Reference:

1. Problem Statement

Develop a Python program that retrieves historical daily stock prices from Yahoo Finance using `yfinance` and calculates the following financial statistics for each security:

- Daily simple returns.
- Average daily return.
- Daily volatility.

The program shall retrieve, prepare, validate, and analyze historical market data before producing a summary DataFrame that allows an investor to compare the historical performance and volatility of multiple securities.

The implementation should be reusable and capable of analyzing different stock symbols and historical date ranges without modifying the underlying calculation methods.

For more detailed description, see:
    docs/02_applied_problems/challenges/01_stock_investing.md
"""

# %% Imports
import yfinance as yf


# %% API
df = yf.download('AAPL, MSFT, GOOG,NVDA',
                 start='2023-01-01',
                 end='2026-12-30',
                 progress=False)


# %% Constants and Input Parameters


