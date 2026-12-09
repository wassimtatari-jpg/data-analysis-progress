import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = {
    'country': [
        'Morocco', 'Morocco', 'Morocco', 'Morocco',
        'Spain', 'Spain', 'Spain', 'Spain',
        'France', 'France', 'France', 'France',
        'Brazil', 'Brazil', 'Brazil', 'Brazil'
    ],
    'food_category': [
        'beef', 'eggs', 'chicken', 'rice',
        'beef', 'eggs', 'chicken', 'rice',
        'beef', 'eggs', 'chicken', 'rice',
        'beef', 'eggs', 'chicken', 'rice'
    ],
    'co2_emission': [
        45, 3, 8, 2,
        65, 4, 12, 3,
        80, 5, 15, 4,
        120, 6, 18, 5
    ]
}

food_consumption = pd.DataFrame(data)

print(food_consumption.groupby("food_category")['co2_emission'].agg(['var','std']))


food_consumption[food_consumption['food_category']=='eggs']['co2_emission'].hist()
plt.show()
plt.figure() 

food_consumption[food_consumption['food_category']=='beef']['co2_emission'].hist()
plt.show()


print(np.quantile(food_consumption['co2_emission'],[0,0.25,0.50,0.75,1]))

emissions_by_country=food_consumption.groupby('country')['co2_emission'].sum()
print(emissions_by_country)
q_1=np.quantile(emissions_by_country,0.25)
q_3=np.quantile(emissions_by_country,0.75)
iqr=q_3-q_1
lower=q_1-1.5*iqr
upper=q_3+1.5*iqr

emissions_by_country_subset=emissions_by_country[(emissions_by_country<lower)|(emissions_by_country>upper)]
print(emissions_by_country_subset)