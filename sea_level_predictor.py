
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')
    
    # Create scatter plot
    plt.figure(figsize=(10, 6))
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], 
                color='blue', label='Original Data')
    
    # Line 1: All data
    slope, intercept, r_value, p_value, std_err = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    years_extended = np.arange(1880, 2051, 1)
    plt.plot(years_extended, intercept + slope * years_extended, 
             'r', label='Best fit line (All data)')
    
    # Line 2: Recent data
    df_recent = df[df['Year'] >= 2000]
    slope_recent, intercept_recent, r_value_recent, p_value_recent, std_err_recent = linregress(
        df_recent['Year'], df_recent['CSIRO Adjusted Sea Level']
    )
    years_recent = np.arange(2000, 2051, 1)
    plt.plot(years_recent, intercept_recent + slope_recent * years_recent, 
             'g', label='Best fit line (2000-2050)')
    
    # Labels
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()
    
    # Save and return
    plt.savefig('sea_level_plot.png')
    return plt.gca()

# Run it
draw_plot()
plt.show()
