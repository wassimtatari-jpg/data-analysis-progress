from rapidfuzz import fuzz
products = [
    'Samsung',
    'Samsng',
    'Apple',
    'Appel',
    'Xiaomi',
    'Xiomi'
]

for index,product in enumerate(products):
    for i in range(index+1,len(products)):
        product_2=products[i]
        print(f"{product},{product_2}={fuzz.ratio(product,product_2)}")