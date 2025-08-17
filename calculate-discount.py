def calculate_discount(price, discount_percent):
    # Calculate the final price after applying a discount if >= 20%.
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
    else:
        final_price = price
    return f"Your final price is: {final_price}"

'''
# Call the function
result = calculate_discount(400000, 30)
# Print the result
print(result)
'''

# Prompt the user for input
price = float(input("Enter the original price: "))
discount_percent = float(input("Enter discount percentage: "))


# Call the function
final_price = calculate_discount(price, discount_percent)

# Print the result
print(final_price)