import pandas as pd

sales = pd.DataFrame({
    "sale_id": range(201, 213),
    "category": [
        "Electronics", "Clothing", "Food",
        "Electronics", "Food", "Clothing",
        "Food", "Electronics", "Clothing",
        "Food", "Electronics", "Clothing"
    ],
    "amount": [
        1200, 150, 80, 950, 60, 200,
        90, 1500, 180, 70, 1100, 220
    ]
})

sample_sales=sales.sample(n=6)
print(sample_sales)
count_category=sample_sales['category'].value_counts()
probabilities=count_category/sample_sales.shape[0]
print(probabilities)
sample_sales_1=sales.sample(n=6,random_state=45)
print(sample_sales_1)
sample_sales_2=sales.sample(n=6,random_state=45)
print(sample_sales_2)

print(sample_sales_1.equals(sample_sales_2))
