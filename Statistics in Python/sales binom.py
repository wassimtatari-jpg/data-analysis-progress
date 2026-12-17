from scipy.stats import binom
import numpy as np

np.random.seed(25)

deals_3_weeks_52=binom.rvs(n=3,p=0.4,size=52)
print(deals_3_weeks_52)

print(deals_3_weeks_52.mean())

deals_3_week=binom.pmf(k=3,n=3,p=0.4)
print(deals_3_week)

one_deal_less=binom.cdf(1,3,0.4)
print(one_deal_less)


seler_deals=1-one_deal_less
print(seler_deals)

sales_pro_40_weekly=3*0.4
print(sales_pro_40_weekly)

sales_pro_35_weekly=3*0.35
print(sales_pro_35_weekly)

sales_pro_50_weekly=3*0.50
print(sales_pro_50_weekly)