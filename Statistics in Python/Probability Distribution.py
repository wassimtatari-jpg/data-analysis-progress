import pandas as pd
import numpy as np

sales_data = pd.DataFrame({
    'order_id': range(101, 121),
    'product_category': [
        'Electronics', 'Clothing', 'Food', 'Electronics',
        'Food', 'Clothing', 'Electronics', 'Food',
        'Clothing', 'Electronics', 'Food', 'Clothing',
        'Electronics', 'Electronics', 'Food', 'Clothing',
        'Food', 'Electronics', 'Clothing', 'Food'
    ],
    'items_per_order': [
        2, 3, 4, 2, 5, 3, 6, 4, 2, 5,
        3, 4, 2, 6, 5, 3, 4, 2, 5, 3
    ],
    'total_amount': [
        120, 250, 80, 450, 110, 180, 700, 95,
        220, 560, 75, 190, 380, 820, 130, 240,
        105, 490, 210, 90
    ]
})
#Probability Distribution
sales_prob=sales_data['items_per_order'].value_counts()/sales_data.shape[0]
print(sales_prob)
#new index
sales_prob=sales_prob.reset_index()
sales_prob.columns=['items_per_order','prob']
print(sales_prob)
#calculate excpted value
expected_value=np.sum(sales_prob['items_per_order']*sales_prob['prob'])
print(expected_value)
#subset value
orders_4_or_more=sales_prob[sales_prob['items_per_order']>=4]
print(orders_4_or_more)
#calculate probabilities
prob_4_or_more=np.sum(orders_4_or_more['prob'])
print(prob_4_or_more)
