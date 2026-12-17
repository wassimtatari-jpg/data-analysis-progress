from scipy.stats import binom
import numpy as np

np.random.seed(25)

customers_100_days=binom.rvs(n=5,p=0.3,size=100)
print(customers_100_days)
print(customers_100_days.mean())

probability_all_5_customers=binom.pmf(k=5,n=5,p=0.3)
print(probability_all_5_customers)

customer_or_less=binom.cdf(1,5,0.3)
print(customer_or_less)

more_one_customer=1-customer_or_less
print(more_one_customer)

average_customers=5*0.3
print(average_customers)