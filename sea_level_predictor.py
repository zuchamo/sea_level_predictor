import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Load data
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    plt.figure(figsize=(10, 5))
    plt.scatter(df["Year"], df["CSIRO Adjusted Sea Level"], s=10, label="Observed Data")

    # Linear regression using full dataset
    res_full = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    years_extended = pd.Series(range(1880, 2051))
    fit_full = res_full.intercept + res_full.slope * years_extended
    plt.plot(years_extended, fit_full, "r", label="Best Fit (1880–2050)")

    # Linear regression for data from year 2000 onwards
    df_recent = df[df["Year"] >= 2000]
    res_recent = linregress(df_recent["Year"], df_recent["CSIRO Adjusted Sea Level"])
    fit_recent = res_recent.intercept + res_recent.slope * years_extended
    plt.plot(years_extended, fit_recent, "g", label="Best Fit (2000–2050)")

    # Final plot adjustments
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")
    plt.legend()
    plt.grid(True)

    # Save and return the plot
    plt.savefig("sea_level_plot.png")
    return plt
