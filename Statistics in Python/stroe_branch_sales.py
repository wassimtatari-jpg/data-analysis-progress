import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = {
    'branch': [
        'Tangier', 'Tangier', 'Tangier', 'Tangier',
        'Rabat', 'Rabat', 'Rabat', 'Rabat',
        'Casablanca', 'Casablanca', 'Casablanca', 'Casablanca',
        'Marrakech', 'Marrakech', 'Marrakech', 'Marrakech'
    ],
    'product': [
        'Laptop', 'Phone', 'Tablet', 'TV',
        'Laptop', 'Phone', 'Tablet', 'TV',
        'Laptop', 'Phone', 'Tablet', 'TV',
        'Laptop', 'Phone', 'Tablet', 'TV'
    ],
    'sales': [
        1200, 800, 500, 1500,
        1400, 900, 600, 1600,
        1800, 1100, 700, 1900,
        1300, 850, 550, 1550
    ]
}

sales_data = pd.DataFrame(data)
#calculate total for every branch
total_sales_branches=sales_data.groupby('branch')['sales'].sum()
print(total_sales_branches)
#calculate Dispersion datas
dispersion_sales_data=sales_data.groupby('branch')['sales'].agg(['var','std'])
print(dispersion_sales_data)
#calculate average sales
average_sales_branches=sales_data.groupby("branch")['sales'].mean()
print(average_sales_branches)
#plotting sales distributions
sales_data[sales_data['branch']=='Tangier']["sales"].hist()
plt.show()
plt.figure()
sales_data[sales_data['branch']=='Casablanca']['sales'].hist()
plt.show()
#calculate first and third Quartile
average_sales_branches2=np.quantile(average_sales_branches,[0.25,0.75])
print(average_sales_branches2)
#calculate IQR
iqr=average_sales_branches2[1]-average_sales_branches2[0]
lower=average_sales_branches2[0]-1.50*iqr
uper=average_sales_branches2[1]+1.50*iqr
print(f"IQR:{iqr}\nLower:{lower}\nUpper:{uper}")
saler_subset=average_sales_branches[(average_sales_branches<lower)|(average_sales_branches>uper)]
print(saler_subset)

