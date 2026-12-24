from scipy.stats import poisson

inform_4_hour=poisson.pmf(4,6)

print(inform_4_hour)


inform_3_less=poisson.cdf(3,6)

print(inform_3_less)


inform_8_more=1-poisson.cdf(8,6)
print(inform_8_more)