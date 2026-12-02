import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "salary": [3000, 3500, 4000, 4500, 5000, 5500, 25000]
})
#calculate mean and median by pandas
mean_salary_pd=df['salary'].mean()
median_salary_pd=df['salary'].median()
print(f'Mean salary:{mean_salary_pd}')
print(f"Median:{median_salary_pd}")
#calculate mean and median by numpy
mean_salary_np=np.mean(df['salary'])
median_salary_np=np.median(df['salary'])
print(f'Mean salary:{mean_salary_np}')
print(f"median salary:{median_salary_np}")
#pinting hisogram
plt.hist(df['salary'])
plt.show()
