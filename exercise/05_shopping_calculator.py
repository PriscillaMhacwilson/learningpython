product_name =input("Enter the product name: ")
product_price = float(input("Enter the product price: "))
quantity_purchased = int(input("Enter quantity purchased: "))
total_amount = product_price * quantity_purchased
print("Product: " , product_name)
print("Total amount:", total_amount)