import pandas as pd

import numpy as np

from scipy.stats import norm

import matplotlib.pyplot as plt

time_1000_dilvery=norm.rvs(35,8,1000)
plt.hist(time_1000_dilvery,bins=10)
plt.show()

delivery_less_30m=norm.cdf(30,35,8)
print(delivery_less_30m)

delivery_more_45m=norm.sf(45,35,8)
print(delivery_more_45m)

delivery_betweem_30m_40m=norm.cdf(40,35,8)-norm.cdf(30,35,8)
print(delivery_betweem_30m_40m)


delivery_time_less25p=norm.ppf(0.25,35,8)
print(delivery_time_less25p)

new_mean=35*0.90

new_std=8*1.25

time_50_dilvery=norm.rvs(new_mean,new_std,50)
plt.hist(time_50_dilvery)
plt.show()