import pandas as pd

deals = pd.DataFrame({
    "product": ["Laptop", "Phone", "Tablet", "Laptop",
                "Phone", "Tablet", "Laptop", "Phone",
                "Tablet", "Laptop"],
    "price": [500, 300, 200, 500, 300, 200, 500, 300, 200, 500]
})

random_deals=deals.sample(n=5,random_state=42)
print(random_deals)

count_product_show=random_deals['product'].value_counts()
probalities=count_product_show/random_deals.shape[0]
print(probalities)