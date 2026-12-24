import numpy as np
import pandas as pd

import matplotlib.pyplot as plt

np.random.seed(25)
delivery_times = pd.Series(
    np.random.normal(35, 8, 1000)
)


delivery_30_operation=delivery_times.sample(30,replace=True)

print(np.mean(delivery_30_operation))


samples_means=[]

for i in range(100):
    delivery_30_operation=delivery_times.sample(30,replace=True)

    mean_30_delivery=np.mean(delivery_30_operation)

    samples_means.append(mean_30_delivery)

print(samples_means)  


pd.Series(samples_means)

plt.hist(samples_means)
plt.show()

print(np.mean(delivery_times))
print(np.std(delivery_times))

print(np.mean(samples_means))
print(np.std(samples_means))