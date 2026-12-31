"""Download stocks via yfinance"""
# %% import libraries
import pandas as pd
import yfinance as yf

# %% function
def download_stocks(ticker_lst: list[str],
                    start_date: str ='2020-01-01',
                    end_date:str = '2026-12-31'
                    ) -> pd.DataFrame:
    """
    Download list of stocks between provided dates. returns as a pandas dataframe.

    Parameters
    ----------
    ticker_lst:
        List of stock tickers.
    start_date:
        Date to begin download of ticker data.
    end_date
        Date to end download of ticker data
    Returns
    -------
        Pandas Dataframe from yahoo finance stock ticker download.
    Raises
    ------
    TypeError:
        Checks the variables are a list and two strings.
    ValueError:
        Checks the list contains values.
    """
    pass
