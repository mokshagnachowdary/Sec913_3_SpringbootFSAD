products = [
    {"name": "TV", "price": 9999.99},
    {"name": "Laptop", "price": 899.99},
    {"name": "Tablet", "price": 299.99},
    {"name": "Headphones", "price": 199.99}
]
#define range
min_price = int(input("Enter min price: "))
max_price = int(input("Enter max price: "))

#Filter products 
filtered = [p for p in products if min_price <= p["price"] <= max_price]
sorted_products = sorted(filtered, key=lambda x: x["price"])

for p in sorted_products:
    print(f"{p['name']}: ${p['price']:.2f}")    