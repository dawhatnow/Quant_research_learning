# Simple stock analysis tool that uses yfinance 
# to download stock data and perform 
# basic statistical analysis on it. 
# The code calculates daily returns, descriptive statistics, 
# visualizes the distribution of returns, 
# and calculates annualized return, 
# volatility, and Sharpe ratio.


import yfinance as yf
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
# scipy.stats is used to calculate the p-value for the t-test
import scipy.stats as stats

# Download AAPL Data
aapl = yf.download("AAPL", start="2025-09-01", end="2026-09-01")["Close"]
# print(aapl)

# Calculate daily returns
# pct_change() calculates the percentage change between the current and a prior element
# The percentage change is calculated as (current - prior) / prior * 100.
# dropna() removes any NaN values from the series
aapl_returns = aapl.pct_change().dropna()
# print(type(aapl_returns))

#Descriptive Statistics
mean = aapl_returns.mean()
# print(type(mean)) -> series
median = aapl_returns.median()
variance = aapl_returns.var()
std_dev = aapl_returns.std()
skewness = aapl_returns.skew()
kurtosis = aapl_returns.kurtosis()

# print("Descriptive Statistics for AAPL Daily Returns:")
# print(f"Mean: {float(mean.iloc[0]):.4f}")
# print(f"Median: {float(median.iloc[0]):.4f}")
# print(f"Variance: {float(variance.iloc[0]):.4f}")
# print(f"Standard Deviation: {float(std_dev.iloc[0]):.4f}")
# print(f"Skewness: {float(skewness.iloc[0]):.4f}")
# print(f"Kurtosis: {float(kurtosis.iloc[0]):.4f}")


# visualizing the distribution of returns using a histogram
plt.figure(figsize=(12, 6))
plt.hist(aapl_returns, bins=50, density=True, alpha=0.6, color='skyblue')

#overlay normal distribution curve
# mu, sigma = mean, std_dev
# x = np.linspace(mu - 3*sigma, mu + 3*sigma,100)
# plt.plot(x, stats.norm.pdf(x, mu, sigma), color='red', linewidth=2)

# plt.title("AAPL Daily Returns Distribution vs Normal Curve")
# plt.xlabel("Daily Return")
# plt.ylabel("Density")
# plt.show()

# 95% confidence interval
# n = len(aapl_returns)
# z = stats.norm.ppf(0.975)  # for 95% CI
# ci_lower = mean - z * (std_dev / np.sqrt(n))
# ci_upper = mean + z * (std_dev / np.sqrt(n))

# print(f"95% Confidence Interval for Mean Daily Return: [{float(ci_lower.iloc[0]):.5f}, {float(ci_upper.iloc[0]):.5f}]")

# Annualized stats + Sharpe Ratio
annual_return = mean * 252
annual_volatility = std_dev * np.sqrt(252)
sharpe_ratio = annual_return / annual_volatility

print(f"Annualized Return: {float(annual_return.iloc[0]):.2%}")
print(f"Annualized Volatility: {float(annual_volatility.iloc[0]):.2%}")
print(f"Sharpe Ratio: {float(sharpe_ratio.iloc[0]):.2f}")