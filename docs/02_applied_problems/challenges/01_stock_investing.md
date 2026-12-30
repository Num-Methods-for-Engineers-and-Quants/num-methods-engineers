# Challenge: Compute Stock Returns and Volatility

## 1. Background

Historical stock prices provide the foundation for quantitative financial analysis. However, analyzing stock prices directly can be misleading because securities trade at different price levels.

Financial analysts typically convert historical prices into returns to evaluate investment performance, compare securities, and quantify financial risk.

Two fundamental statistical measures used in investment analysis are:

- **Average return:** The arithmetic mean of historical periodic returns.
- **Volatility:** The standard deviation of historical periodic returns, representing the variability of investment performance.

These measures form the foundation for more advanced financial models, including portfolio optimization, risk assessment, asset allocation, financial forecasting, and Monte Carlo simulations.

This challenge introduces the acquisition and analysis of historical financial market data using the `yfinance` Python library.

## 2. Problem Statement

Develop a Python program that retrieves historical daily stock prices from Yahoo Finance using `yfinance` and calculates the following financial statistics for each security:

- Daily simple returns.
- Average daily return.
- Daily volatility.

The program shall retrieve, prepare, validate, and analyze historical market data before producing a summary DataFrame that allows an investor to compare the historical performance and volatility of multiple securities.

The implementation should be reusable and capable of analyzing different stock symbols and historical date ranges without modifying the underlying calculation methods.

## 3. Learning Objectives

Upon completing this challenge, you should be able to:

- Retrieve historical financial data using `yfinance`.
- Understand the structure of financial time-series data.
- Work with pandas DataFrames and hierarchical column indexes.
- Distinguish between closing and adjusted closing prices.
- Prepare and validate externally sourced financial data.
- Calculate percentage changes between consecutive observations.
- Apply descriptive statistical methods to financial data.
- Handle missing and undefined observations.
- Construct summary DataFrames from calculated statistics.
- Interpret the relationship between investment returns and volatility.
- Independently verify computational results.
- Develop reusable financial analysis functions.
- Separate data acquisition from mathematical computation.

## 4. Mathematical Foundations

### 4.1 Mathematical Notation

| Symbol | Description |
| --- | --- |
| $P_t$ | Adjusted closing price at time $t$ |
| $P_{t-1}$ | Adjusted closing price during the previous trading day |
| $r_t$ | Daily simple return at time $t$ |
| $\bar{r}$ | Arithmetic mean of daily returns |
| $s$ | Sample standard deviation of daily returns |
| $n$ | Number of valid return observations |
| $N$ | Number of closing price observations |
| $\epsilon$ | Numerical comparison tolerance |

### 4.2 Daily Simple Return

The daily simple return measures the relative change in price between consecutive trading days.

$$
r_t = \frac{P_t-P_{t-1}}{P_{t-1}}
$$

An equivalent expression is:

$$
r_t = \frac{P_t}{P_{t-1}}-1
$$

#### Example

If a stock closes at $100 on one trading day and $103 on the following trading day:

$$
r_t = \frac{103-100}{100}
$$

$$
r_t = 0.03
$$

The daily return is 0.03, or 3%.

A positive return indicates an increase in value, while a negative return indicates a decrease in value.

Because the first closing price does not have a preceding observation, its daily return cannot be calculated.

For a complete price series containing no missing observations:

$$
n=N-1
$$

For example, 252 closing price observations will produce 251 valid daily return observations.

### 4.3 Average Daily Return

The arithmetic mean of the daily returns is calculated as:

$$
\bar{r}=\frac{1}{n}\sum_{i=1}^{n}r_i
$$

The arithmetic mean represents the average daily return observed during the analysis period.

A positive average return indicates that daily returns were positive on average. A negative average return indicates that daily returns were negative on average.

The arithmetic mean should not be confused with cumulative return, geometric mean return, or compounded investment performance.

### 4.4 Daily Volatility

For this challenge, historical daily volatility shall be calculated using the sample standard deviation of daily returns.

The sample variance is calculated as:

$$
s^2=\frac{1}{n-1}\sum_{i=1}^{n}(r_i-\bar{r})^2
$$

The sample standard deviation is calculated as:

$$
s=\sqrt{\frac{1}{n-1}\sum_{i=1}^{n}(r_i-\bar{r})^2}
$$

The sample standard deviation uses $n-1$ in the denominator rather than $n$.

This convention is consistent with the default behavior of the pandas `std()` method, which uses `ddof=1`.

A higher standard deviation indicates greater variability in historical daily returns. A lower standard deviation indicates less variability.

Volatility measures variability in both positive and negative returns. It does not exclusively measure the likelihood of losing money.

### 4.5 Sample Versus Population Standard Deviation

The population standard deviation is calculated as:

$$
\sigma=\sqrt{\frac{1}{n}\sum_{i=1}^{n}(r_i-\mu)^2}
$$

Where $\mu$ represents the population mean.

| Statistical measure | Denominator | pandas parameter |
| --- | --- | --- |
| Population standard deviation | $n$ | `ddof=0` |
| Sample standard deviation | $n-1$ | `ddof=1` |

Historical stock returns are treated in this challenge as a sample of a broader underlying return-generating process.

Therefore, sample standard deviation shall be used throughout the primary analysis.

## 5. Data Acquisition

### 5.1 Required Libraries

The following libraries may be used:

```python
import pandas as pd
import numpy as np
import yfinance as yf
```

The primary responsibilities of each library are:

| Library | Responsibility |
| --- | --- |
| `yfinance` | Historical financial data acquisition |
| `pandas` | Time-series manipulation and statistical analysis |
| `numpy` | Numerical computation and independent verification |

Matplotlib may be used for optional visualization extensions.

Do not use specialized portfolio analysis or financial modeling libraries for the primary challenge.

### 5.2 Securities and Market Benchmarks

Retrieve historical adjusted closing prices for the following 15 stocks and two exchange-traded funds (ETFs).

#### Individual Stocks

| Symbol | Company | Sector |
| --- | --- | --- |
| AAPL | Apple Inc. | Technology |
| MSFT | Microsoft Corporation | Technology |
| GOOG | Alphabet Inc., Class C | Communication Services |
| NVDA | NVIDIA Corporation | Technology |
| AMZN | Amazon.com Inc. | Consumer Discretionary |
| JPM | JPMorgan Chase & Co. | Financials |
| BRK-B | Berkshire Hathaway Inc., Class B | Financials |
| XOM | Exxon Mobil Corporation | Energy |
| JNJ | Johnson & Johnson | Healthcare |
| PG | Procter & Gamble Co. | Consumer Staples |
| CAT | Caterpillar Inc. | Industrials |
| AWK | American Water Works Company Inc. | Utilities |
| WM | Waste Management Inc. | Industrials |
| NEE | NextEra Energy Inc. | Utilities |
| WMT | Walmart Inc. | Consumer Staples |

#### Market Benchmarks

| Symbol | Fund | Purpose |
| --- | --- | --- |
| SPY | SPDR S&P 500 ETF Trust | Broad US equity market benchmark |
| QQQ | Invesco QQQ Trust | Nasdaq-100 benchmark |

Apply the same return and volatility calculations to all 17 securities. Include both ETFs in the summary, but identify individual-stock extrema separately from benchmark results. The ETFs are benchmark proxies, not individual stocks. These securities are selected for educational comparison, not as investment recommendations.

Use Yahoo Finance ticker syntax (`BRK-B`, not `BRK.B`). The implementation should allow additional securities to be included without changing the calculation functions.

### 5.3 Analysis Period

Use the following fixed historical analysis period:

| Parameter | Value |
| --- | --- |
| Start date | 2025-01-01 |
| End date | 2026-01-01 |
| Observation frequency | Daily |
| Price basis | Adjusted closing price |
| Currency | USD |
| Annualization | Not required |

A fixed historical period is used to improve reproducibility.

Note that the `end` parameter in `yfinance.download()` is exclusive. Consequently, the specified period includes available trading observations during the 2025 calendar year.

Weekends and market holidays will not ordinarily appear in the downloaded daily price data.

### 5.4 Initial Configuration

Use the following configuration as a starting point:

```python
import pandas as pd
import numpy as np
import yfinance as yf

# Analysis configuration

tickers = [
    "AAPL", "MSFT", "GOOG", "NVDA", "AMZN",
    "JPM", "BRK-B", "XOM", "JNJ", "PG",
    "CAT", "AWK", "WM", "NEE", "WMT",
    "SPY", "QQQ"
]

start_date = "2025-01-01"
end_date = "2026-01-01"

interval = "1d"
```

Complete the data acquisition and subsequent calculations independently.

### 5.5 Data Acquisition Requirements

Investigate the `yf.download()` function and determine how to:

- Download multiple securities in a single request.
- Specify beginning and ending dates.
- Specify daily observation frequency.
- Request automatically adjusted historical prices.
- Disable unnecessary progress output.
- Extract the required closing price information.

Explicitly specify the `auto_adjust` parameter rather than relying on its default value.

Suggested configuration:

```python
auto_adjust = True
```

When automatic adjustment is enabled, the `Close` field represents the adjusted closing price series provided by `yfinance`.

### 5.6 Expected Raw Data Structure

The downloaded financial dataset may contain multiple price attributes for each security.

| Attribute | Description |
| --- | --- |
| Open | Opening trading price |
| High | Highest trading price |
| Low | Lowest trading price |
| Close | Closing price, adjusted when automatic adjustment is enabled |
| Volume | Number of shares traded |

Depending on the download configuration and installed library version, the resulting DataFrame may contain a hierarchical column index (`MultiIndex`).

Inspect the downloaded DataFrame to determine its actual structure before extracting closing prices.

Suggested variable name:

```python
raw_data
```

### 5.7 Adjusted Versus Unadjusted Prices

Corporate actions can affect historical stock prices without necessarily representing equivalent economic gains or losses.

Examples include:

- Stock splits.
- Cash dividends.
- Reverse stock splits.

Adjusted closing prices account for applicable corporate actions using the data provider's adjustment methodology.

For this challenge, adjusted prices shall be used to calculate historical returns.

Do not independently add dividends to returns calculated from a dividend-adjusted price series, as this could result in double counting.

## 6. Data Preparation

### 6.1 Extract Closing Prices

Extract the adjusted closing price series for each security and construct a DataFrame containing only the required prices.

Suggested variable name:

```python
prices_df
```

The resulting DataFrame should have the following conceptual structure:

| Date | AAPL | MSFT | ... | SPY | QQQ |
| --- | ---: | ---: | --- | ---: | ---: |
| First trading day | Price | Price | ... | Price | Price |
| Second trading day | Price | Price | ... | Price | Price |
| Third trading day | Price | Price | ... | Price | Price |
| ... | ... | ... | ... | ... | ... |
| Final trading day | Price | Price | ... | Price | Price |

Each row shall represent a trading day, and each column shall represent an individual security.

### 6.2 Inspect the Data

Determine the following characteristics of the prepared dataset:

- Number of observations.
- Number of securities.
- Beginning observation date.
- Ending observation date.
- Column names.
- Index type.
- Data types.
- Number of missing observations.
- Number of duplicate dates.
- Minimum closing price for each security.

### 6.3 Validate the Data

Before calculating returns, verify that:

- The download returned a nonempty DataFrame.
- All requested stock symbols are present.
- Each security contains usable price observations.
- The date index is chronological.
- The date index contains no duplicate observations.
- All nonmissing closing prices are finite and positive.
- Closing prices are represented by numeric data types.

For the primary challenge, require complete price observations for all requested securities.

If unexpected missing price observations are detected, report them and stop the analysis until the data issue has been investigated.

Do not silently replace missing prices with zero, forward-fill missing prices, or interpolate financial market observations.

### 6.4 Preserve Original Data

The original downloaded data and prepared closing price DataFrame shall not be modified during the return calculations.

Maintain separate DataFrames for:

```text
raw_data
prices_df
returns_df
summary_df
```

Each DataFrame should have a clearly defined responsibility.

## 7. Functional Requirements

### FR-01 — Retrieve Historical Market Data

Develop a method for retrieving historical stock prices using the specified configuration.

Requirements:

- Accept multiple stock symbols.
- Accept a beginning date.
- Accept an ending date.
- Retrieve daily historical data.
- Explicitly request adjusted prices.
- Identify unsuccessful or incomplete downloads.

### FR-02 — Prepare Closing Price Data

Extract the required closing price information from the downloaded dataset.

Requirements:

- Produce a DataFrame containing one column per security.
- Preserve the trading date index.
- Remove unrelated price attributes from the prepared DataFrame.
- Preserve the original downloaded dataset.

### FR-03 — Validate Closing Price Data

Perform the data validation checks identified in Section 6.

Report any validation failures before proceeding with the financial calculations.

### FR-04 — Calculate Daily Returns

Calculate the daily simple return for each stock.

Requirements:

- Calculate returns independently for each security.
- Preserve the original stock symbols.
- Preserve the trading date index.
- Express returns as decimals rather than percentages.
- Retain full computational precision.
- Do not modify the original closing price DataFrame.

Store the calculated returns in a separate DataFrame.

Suggested variable name:

```python
returns_df
```

Investigate the pandas `pct_change()` method.

Despite its name, `pct_change()` calculates fractional changes rather than percentage-formatted values.

Ensure that missing price observations are not automatically filled during the calculation.

### FR-05 — Handle Undefined Returns

Identify and appropriately handle undefined returns generated during the calculation.

Requirements:

- Do not replace the first daily return with zero.
- Exclude undefined returns from statistical calculations.
- Determine the number of valid return observations for each security.
- Verify that a complete price series produces one fewer valid return than price observations.

### FR-06 — Calculate Average Daily Returns

Calculate the arithmetic mean of the valid daily returns for each stock.

Requirements:

- Calculate the mean independently for each security.
- Exclude undefined observations.
- Express the results as decimals.
- Retain full computational precision.

Suggested variable name:

```python
average_returns
```

### FR-07 — Calculate Daily Volatility

Calculate the sample standard deviation of the daily returns for each stock.

Requirements:

- Use sample standard deviation.
- Specify `ddof=1`.
- Exclude undefined observations.
- Express the results as decimals.
- Do not annualize the results.
- Retain full computational precision.

Suggested variable name:

```python
volatility
```

### FR-08 — Construct Summary DataFrame

Construct a new DataFrame containing one row for each security.

The summary DataFrame shall contain the following columns:

| Column | Description |
| --- | --- |
| `Average Daily Return` | Arithmetic mean of daily returns |
| `Daily Volatility` | Sample standard deviation of daily returns |

The security ticker symbols shall serve as the DataFrame index.

Suggested variable name:

```python
summary_df
```

### FR-09 — Display Results

Display the following information:

- Analysis configuration.
- Actual observation period.
- Number of price observations.
- Number of valid return observations.
- First five closing price observations.
- Last five closing price observations.
- First five daily return observations.
- Summary statistics DataFrame.

Display calculated returns and volatility to six decimal places.

Rounding shall be applied for presentation purposes only.

### FR-10 — Interpret Results

Using the calculated summary statistics, identify:

- The stock with the highest average daily return.
- The stock with the lowest average daily return.
- The stock with the highest daily volatility.
- The stock with the lowest daily volatility.

Compare the individual-stock results with SPY and QQQ. Provide a brief written interpretation of the results.

Do not assume that the security with the highest historical average return represents the best future investment.

### FR-11 — Preserve the Historical Dataset

Export the prepared closing price DataFrame to a CSV file.

Suggested filename:

```text
historical_stock_prices_2025.csv
```

Record the following acquisition metadata:

- Data source.
- Retrieval date.
- Requested stock symbols.
- Requested analysis period.
- Actual observation period.
- Price adjustment configuration.
- Number of observations.
- Installed `yfinance` version.

The saved dataset should allow the analysis to be reproduced without requiring another network request.

## 8. Suggested Implementation Structure

### 8.1 Phase I — Procedural Implementation

Initially, complete the challenge as a procedural Python script.

Focus on understanding:

- How the financial data is retrieved.
- How the downloaded DataFrame is structured.
- How the required price data is extracted.
- How each mathematical calculation is performed.
- How the calculated statistics are assembled.

Suggested Spyder cell structure:

```python
# %% Imports

# %% Analysis Configuration

# %% Historical Data Acquisition

# %% Data Inspection

# %% Data Preparation

# %% Data Validation

# %% Daily Return Calculations

# %% Average Return Calculations

# %% Volatility Calculations

# %% Summary Statistics

# %% Results and Interpretation

# %% Data Export
```

### 8.2 Phase II — Functional Implementation

Once the procedural implementation has been verified, refactor the program into reusable functions.

| Function | Responsibility | Return Type |
| --- | --- | --- |
| `download_stock_data()` | Retrieve historical market data | `pd.DataFrame` |
| `extract_closing_prices()` | Extract adjusted closing prices | `pd.DataFrame` |
| `validate_price_data()` | Validate prepared price observations | `None` |
| `calculate_daily_returns()` | Calculate daily simple returns | `pd.DataFrame` |
| `calculate_average_returns()` | Calculate arithmetic mean returns | `pd.Series` |
| `calculate_volatility()` | Calculate sample standard deviations | `pd.Series` |
| `create_summary()` | Assemble calculated statistics | `pd.DataFrame` |
| `display_results()` | Display analysis results | `None` |

Use descriptive variable names, type hints, and docstrings.

The validation function should raise an appropriate exception when required validation criteria are not satisfied.

Avoid unnecessary classes, external configuration files, and architectural complexity.

### 8.3 Separation of Responsibilities

The implementation should separate financial data acquisition from mathematical computation.

```text
Historical Data Acquisition
            |
            v
    Data Preparation
            |
            v
     Data Validation
            |
            v
 Daily Return Calculation
            |
            v
   Statistical Analysis
            |
            v
    Summary DataFrame
            |
            v
  Results and Interpretation
```

The mathematical calculation functions should operate independently of `yfinance`.

This allows the same calculation functions to process data originating from:

- Yahoo Finance.
- CSV files.
- Excel workbooks.
- Financial databases.
- Synthetic datasets.
- Alternative financial data providers.

## 9. Expected Output

The exact numerical results will depend on the historical data returned by the financial data provider.

The summary DataFrame shall have the following structure:

```text
       Average Daily Return    Daily Volatility
Stock
AAPL                x.xxxxxx            x.xxxxxx
MSFT                x.xxxxxx            x.xxxxxx
GOOG                x.xxxxxx            x.xxxxxx
...                 ...                 ...
SPY                 x.xxxxxx            x.xxxxxx
QQQ                 x.xxxxxx            x.xxxxxx
```

Do not hard-code expected historical return or volatility values.

Use the deterministic verification dataset in Section 10 to establish mathematical correctness.

## 10. Deterministic Verification Dataset

### 10.1 Purpose

Historical financial data may be revised, adjusted, or temporarily unavailable.

Consequently, mathematical verification should not depend exclusively on externally sourced market data.

Use the following small synthetic dataset to independently verify the return and volatility calculations.

### 10.2 Verification Data

```python
verification_prices = pd.DataFrame(
    {
        "STOCK_A": [100.0, 110.0, 99.0],
        "STOCK_B": [100.0, 105.0, 110.25],
        "STOCK_C": [100.0, 95.0, 90.25]
    }
)
```

### 10.3 Expected Daily Returns

| Observation | STOCK_A | STOCK_B | STOCK_C |
| --- | ---: | ---: | ---: |
| 0 | NaN | NaN | NaN |
| 1 | 0.10 | 0.05 | -0.05 |
| 2 | -0.10 | 0.05 | -0.05 |

### 10.4 Expected Summary Statistics

| Stock | Average Daily Return | Daily Volatility |
| --- | ---: | ---: |
| STOCK_A | 0.000000 | 0.141421 |
| STOCK_B | 0.050000 | 0.000000 |
| STOCK_C | -0.050000 | 0.000000 |

These values shall be used to verify the mathematical implementation independently of historical market data.

### 10.5 Manual Verification

Independently calculate the average return and sample standard deviation for `STOCK_A` using the mathematical equations provided in Section 4.

Compare the manually calculated results against the Python implementation.

## 11. Verification and Validation

### 11.1 Data Acquisition Validation

| Test ID | Test Description | Expected Result | Completed |
| --- | --- | --- | --- |
| DA-01 | Historical download successful | True | ☐ |
| DA-02 | Downloaded DataFrame is nonempty | True | ☐ |
| DA-03 | All requested securities present | True | ☐ |
| DA-04 | Requested date boundaries respected | True | ☐ |
| DA-05 | Automatic price adjustment enabled | True | ☐ |
| DA-06 | Daily observation frequency requested | True | ☐ |
| DA-07 | Acquisition metadata recorded | True | ☐ |

### 11.2 Input Data Validation

| Test ID | Test Description | Expected Result | Completed |
| --- | --- | --- | --- |
| IV-01 | Number of price columns | `len(tickers)` (17 for initial configuration) | ☐ |
| IV-02 | Missing price observations | 0 | ☐ |
| IV-03 | All prices positive and finite | True | ☐ |
| IV-04 | Date index chronological | True | ☐ |
| IV-05 | Duplicate dates | 0 | ☐ |
| IV-06 | Unique stock symbols | True | ☐ |
| IV-07 | Numeric price data types | True | ☐ |

### 11.3 Mathematical Calculation Validation

Use the deterministic verification dataset.

| Test ID | Test Description | Expected Result | Completed |
| --- | --- | ---: | --- |
| CV-01 | STOCK_A first return | 0.10 | ☐ |
| CV-02 | STOCK_A second return | -0.10 | ☐ |
| CV-03 | STOCK_B first return | 0.05 | ☐ |
| CV-04 | STOCK_C first return | -0.05 | ☐ |
| CV-05 | STOCK_A average return | 0.00 | ☐ |
| CV-06 | STOCK_B average return | 0.05 | ☐ |
| CV-07 | STOCK_C average return | -0.05 | ☐ |
| CV-08 | STOCK_A volatility | 0.141421 | ☐ |
| CV-09 | STOCK_B volatility | 0.00 | ☐ |
| CV-10 | STOCK_C volatility | 0.00 | ☐ |
| CV-11 | Valid returns per security | 2 | ☐ |

### 11.4 Historical Analysis Validation

| Test ID | Test Description | Expected Result | Completed |
| --- | --- | --- | --- |
| HV-01 | First return observation undefined | True | ☐ |
| HV-02 | Valid returns per security | $N-1$ | ☐ |
| HV-03 | Return column names preserved | True | ☐ |
| HV-04 | Return date index preserved | True | ☐ |
| HV-05 | All calculated valid returns finite | True | ☐ |
| HV-06 | Volatility values nonnegative | True | ☐ |
| HV-07 | Original closing prices unchanged | True | ☐ |

### 11.5 Output Validation

| Test ID | Test Description | Expected Result | Completed |
| --- | --- | --- | --- |
| OV-01 | Summary DataFrame dimensions | `(len(tickers), 2)` (17, 2 for initial configuration) | ☐ |
| OV-02 | Missing summary statistics | 0 | ☐ |
| OV-03 | Negative volatility values | 0 | ☐ |
| OV-04 | Stock symbols used as index | True | ☐ |
| OV-05 | Returns expressed as decimals | True | ☐ |
| OV-06 | Volatility expressed as decimals | True | ☐ |
| OV-07 | Historical dataset exported | True | ☐ |
| OV-08 | Results independently reproducible | True | ☐ |

### 11.6 Numerical Tolerance

When comparing floating-point calculations against rounded expected values, use an absolute tolerance of:

$$
\epsilon=10^{-6}
$$

A calculated value is considered acceptable when:

$$
|x_{\text{calculated}}-x_{\text{expected}}|\leq\epsilon
$$

Investigate the NumPy `isclose()` and `allclose()` functions.

When testing a specified absolute tolerance, explicitly set the relative tolerance to zero.

Avoid requiring exact floating-point equality for calculated financial statistics.

## 12. Edge Case Testing

Evaluate the mathematical implementation using alternative datasets.

### 12.1 Valid and Insufficient Data

| Test ID | Input Prices | Expected Average Return | Expected Volatility | Completed |
| --- | --- | ---: | ---: | --- |
| EC-01 | `[100, 100, 100]` | 0.00 | 0.00 | ☐ |
| EC-02 | `[100, 110, 121]` | 0.10 | 0.00 | ☐ |
| EC-03 | `[100, 90, 81]` | -0.10 | 0.00 | ☐ |
| EC-04 | `[100, 110, 99]` | 0.00 | 0.141421 | ☐ |
| EC-05 | `[100, 110]` | 0.10 | NaN | ☐ |
| EC-06 | `[100]` | NaN | NaN | ☐ |

EC-05 demonstrates that at least two valid return observations are required to calculate sample standard deviation.

EC-06 demonstrates that at least two closing price observations are required to calculate a daily return.

These tests apply directly to the mathematical calculation functions. The complete analysis workflow may reject datasets containing insufficient observations.

### 12.2 Invalid Input Data

| Test ID | Input Condition | Expected Behavior | Completed |
| --- | --- | --- | --- |
| EI-01 | Empty DataFrame | Raise exception | ☐ |
| EI-02 | Zero closing price | Raise exception | ☐ |
| EI-03 | Negative closing price | Raise exception | ☐ |
| EI-04 | Missing closing price | Raise exception | ☐ |
| EI-05 | Nonnumeric closing price | Raise exception | ☐ |
| EI-06 | Infinite closing price | Raise exception | ☐ |
| EI-07 | Duplicate trading dates | Raise exception | ☐ |
| EI-08 | Unsorted trading dates | Raise exception | ☐ |
| EI-09 | Missing requested security | Raise exception | ☐ |
| EI-10 | Insufficient observations for complete analysis | Raise exception | ☐ |

## 13. Independent Numerical Verification

After completing the pandas implementation, independently calculate the financial statistics using alternative computational approaches.

### 13.1 Daily Returns

Calculate daily returns using the mathematical expression:

$$
r_t=\frac{P_t}{P_{t-1}}-1
$$

Compare the results against those produced by pandas.

### 13.2 Average Return

Implement the arithmetic mean directly using:

$$
\bar{r}=\frac{\sum_{i=1}^{n}r_i}{n}
$$

Compare the result against the pandas mean calculation.

### 13.3 Sample Standard Deviation

Implement the sample standard deviation directly using:

$$
s=\sqrt{\frac{\sum_{i=1}^{n}(r_i-\bar{r})^2}{n-1}}
$$

Compare the result against both pandas and NumPy.

### 13.4 Verification Summary

| Test ID | Calculation | Comparison Method | Completed |
| --- | --- | --- | --- |
| NV-01 | Daily returns | Direct formula vs. pandas | ☐ |
| NV-02 | Arithmetic mean | Direct formula vs. pandas | ☐ |
| NV-03 | Sample standard deviation | Direct formula vs. pandas | ☐ |
| NV-04 | Arithmetic mean | NumPy vs. pandas | ☐ |
| NV-05 | Sample standard deviation | NumPy vs. pandas | ☐ |
| NV-06 | Numerical agreement | Absolute tolerance of $10^{-6}$ | ☐ |

The objective is to verify the underlying mathematical operations rather than relying exclusively on library implementations.

## 14. Discussion Questions

After completing the implementation, answer the following questions:

### Financial Data Acquisition

1. What is the difference between closing prices and adjusted closing prices?
2. How can stock splits affect returns calculated from unadjusted historical prices?
3. Why should financial data retrieved from an external provider be validated?
4. Why might the number of trading observations differ from the number of calendar days?
5. What is the purpose of preserving a local copy of historical market data?

### Financial Mathematics

6. Why are returns generally more useful than absolute prices when comparing securities?
7. Why does a complete dataset containing $N$ closing prices produce $N-1$ valid daily returns?
8. Why should the first undefined return not be replaced with zero?
9. What is the difference between sample and population standard deviation?
10. What is the difference between arithmetic average return and cumulative return?
11. Why can a security with zero volatility still have a positive average return?

### Financial Interpretation

12. Does higher volatility necessarily produce higher returns?
13. Can a stock have a positive average return while experiencing substantial individual losses?
14. Does the stock with the highest historical average return necessarily represent the best investment?
15. How might changing the historical analysis period affect the calculated statistics?
16. Is one year of historical data sufficient to reliably estimate future returns and volatility?

### Computational Methods

17. Why should data acquisition be separated from mathematical computation?
18. Why should rounding be avoided during intermediate calculations?
19. Why is an independently constructed verification dataset useful?
20. What are the advantages and limitations of relying on third-party numerical libraries?

## 15. Optional Extensions

Complete these extensions only after the primary implementation has been verified.

### 15.1 Financial Analysis Extensions

| Extension ID | Investigation | Difficulty | Completed |
| --- | --- | --- | --- |
| EX-01 | Calculate cumulative stock returns | Beginner | ☐ |
| EX-02 | Calculate logarithmic returns | Beginner | ☐ |
| EX-03 | Calculate annualized volatility | Beginner | ☐ |
| EX-04 | Calculate annualized compounded returns | Intermediate | ☐ |
| EX-05 | Calculate maximum drawdown | Intermediate | ☐ |
| EX-06 | Calculate rolling average returns | Intermediate | ☐ |
| EX-07 | Calculate rolling volatility | Intermediate | ☐ |
| EX-08 | Calculate risk-adjusted returns | Intermediate | ☐ |

### 15.2 Financial Visualization Extensions

| Extension ID | Investigation | Difficulty | Completed |
| --- | --- | --- | --- |
| EX-09 | Plot historical adjusted closing prices | Beginner | ☐ |
| EX-10 | Plot normalized stock prices | Beginner | ☐ |
| EX-11 | Plot daily returns | Beginner | ☐ |
| EX-12 | Plot daily return distributions | Intermediate | ☐ |
| EX-13 | Plot rolling volatility | Intermediate | ☐ |
| EX-14 | Plot cumulative investment performance | Intermediate | ☐ |

### 15.3 Portfolio Analysis Extensions

| Extension ID | Investigation | Difficulty | Completed |
| --- | --- | --- | --- |
| EX-15 | Construct a return correlation matrix | Intermediate | ☐ |
| EX-16 | Construct a return covariance matrix | Intermediate | ☐ |
| EX-17 | Calculate weighted portfolio returns | Intermediate | ☐ |
| EX-18 | Calculate portfolio volatility | Intermediate | ☐ |
| EX-19 | Investigate portfolio diversification | Intermediate | ☐ |
| EX-20 | Introduce portfolio optimization | Advanced | ☐ |

### 15.4 Numerical and Computational Research Extensions

| Extension ID | Investigation | Difficulty | Completed |
| --- | --- | --- | --- |
| EX-21 | Compare simple and logarithmic returns | Intermediate | ☐ |
| EX-22 | Investigate sensitivity to historical analysis periods | Intermediate | ☐ |
| EX-23 | Investigate statistical estimation using different sample sizes | Advanced | ☐ |
| EX-24 | Investigate numerical stability of variance algorithms | Advanced | ☐ |
| EX-25 | Estimate return uncertainty using bootstrap resampling | Advanced | ☐ |
| EX-26 | Investigate Monte Carlo convergence | Advanced | ☐ |
| EX-27 | Simulate stock prices using geometric Brownian motion | Advanced | ☐ |

Extensions EX-23 through EX-27 provide opportunities for independent investigations within a Numerical Methods or Applied Computational Modeling repository.

These investigations should be treated as separate computational studies rather than additional requirements of the primary challenge.

## 16. Completion Criteria

The challenge is considered complete when:

- Historical financial data has been successfully retrieved.
- Adjusted closing prices have been correctly extracted.
- Historical price data has been validated.
- Daily returns have been calculated correctly.
- Average daily returns have been calculated correctly.
- Daily volatility has been calculated correctly.
- The summary DataFrame satisfies the output requirements.
- All primary verification tests have passed.
- Edge cases have been investigated.
- Mathematical results have been independently verified.
- The implementation has been refactored into reusable functions.
- Functions contain appropriate type hints and docstrings.
- Historical price data and acquisition metadata have been preserved.
- Discussion questions have been answered.
- The financial meaning and limitations of the calculated statistics can be explained independently.

Optional extensions are not required for completion.

## 17. Deliverables

| Deliverable | Suggested Filename |
| --- | --- |
| Challenge documentation | `stock_returns_and_volatility.md` |
| Python implementation | `stock_returns_and_volatility.py` |
| Automated tests | `test_stock_returns_and_volatility.py` |
| Historical financial dataset | `historical_stock_prices_2025.csv` |
| Data acquisition metadata | `data_metadata.md` |
| Study notes and observations | `study_notes.md` |

## 18. References

### Python Documentation

- yfinance: https://ranaroussi.github.io/yfinance/
- pandas: https://pandas.pydata.org/docs/
- NumPy: https://numpy.org/doc/

### Computational Science References

- John V. Guttag, *Introduction to Computation and Programming Using Python*, Third Edition.
- Jaan Kiusalaas, *Numerical Methods in Engineering with Python 3*.
- Amos Gilat and Vish Subramaniam, *Numerical Methods for Engineers and Scientists*.

Relevant study topics include:

- Computational abstraction.
- Testing and debugging.
- Numerical accuracy.
- Probability and statistics.
- Experimental data analysis.
- Statistical estimation.
- Computational modeling.

## 19. Limitations

This challenge is intended for educational purposes.

Historical returns and volatility describe past observations and do not guarantee future investment performance.

The analysis does not explicitly model:

- Transaction costs.
- Taxes.
- Bid-ask spreads.
- Market liquidity.
- Inflation.
- Changing market conditions.
- Extreme market events.
- Individual investment objectives.

Historical data obtained through `yfinance` is subject to provider availability, data revisions, adjustment methodologies, and applicable usage restrictions.

The primary objective is to develop a reliable computational foundation for more advanced quantitative financial analysis.
