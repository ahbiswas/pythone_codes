prices = {
    "pen": 10,
    "pencil": 5,
    "notebook": 50,
    "eraser": 3,
    "sharpener": 7
}
product = input("Enter the product name: ").lower()
if product in prices:
    print(f"The price of {product} is {prices[product]}")
else:
    print("Product not found")
