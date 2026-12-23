import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import norm

np.random.seed(25)

compensations = norm.rvs(500, 150, 1000)

plt.hist(compensations,bins=10)
plt.show()

compensation_less_400=norm.cdf(400,500,150)
print(compensation_less_400)

compensation_more_650=norm.sf(650,500,150)
print(compensation_more_650)

compensation_between_600_350=norm.cdf(600,500,150)-norm.cdf(350,500,150)
print(compensation_between_600_350)

compensation_less_25_pre=norm.ppf(0.25,500,150)
print(compensation_less_25_pre)

new_comensation=1.15*500
print(new_comensation)

new_std=1.2*150
print(new_std)

compensations_new=norm.rvs(575,180,50)
plt.hist(compensations_new)
plt.show()