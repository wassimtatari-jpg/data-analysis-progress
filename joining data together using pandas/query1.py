import pandas as pd

orders = pd.DataFrame({
    "customer": ["Wassim", "Ali", "Omar", "Salem", "Ahmad", "Khaled"],
    "city": ["Tangier", "Rabat", "Tangier", "Casablanca", "Rabat", "Tangier"],
    "price": [250, 150, 400, 90, 300, 180],
    "quantity": [2, 5, 3, 1, 6, 4]
})
price_greater200=orders.query('price>200')
print(price_greater200)
price_cauntity=orders.query("price>=150&quantity>3")
print(price_cauntity)
third_table=orders.query("city=='Tangier'|price>300")
print(third_table)
min_price=200
table4=orders.query('price>@min_price')
print(table4)