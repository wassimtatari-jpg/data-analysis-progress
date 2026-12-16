import numpy as np

from scipy.stats import uniform

import matplotlib.pyplot as plt

min_time=0

max_time=45

prop_less_than_8=uniform.cdf(8,min_time,max_time-min_time)

print(f"Probability of waiting less 8 min: {prop_less_than_8}")

prob_greater_than_25=1-uniform.cdf(25,min_time,max_time-min_time)

print(f"Probability of waiting greater than 25 min:{prob_greater_than_25}")

prob_between_15_and_35=uniform.cdf(35,min_time,max_time-min_time)-uniform.cdf(15,min_time,max_time-min_time)

print(f'Probability of waiting between 15 and 35 min {prob_between_15_and_35}')


np.random.seed(527)

wait_times=uniform.rvs(min_time,max_time-min_time,1000)

print(wait_times)

plt.hist(wait_times,bins=[0,10,20,30,45])
plt.show()