import pandas as pd

# Create the Series with custom labels
products = pd.Series(
    [700, 150, 300],
    index=['Laptop', 'Mouse', 'Keyboard'])

laptop_price = products['Laptop']
first_two_products = products.iloc[:2]

print("Full Series:")
print(products)

print("\nPrice of Laptop:")
print(laptop_price)

print("\nFirst Two Products (Positional Slicing):")
print(first_two_products)
