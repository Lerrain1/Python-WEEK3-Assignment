def calculate_discount(price,discount_percent):
    """
    Calculate the discount amount and the final price after discount.

    Parameters:
    price (float): The original price of the item.
    discount_percent (float): The discount percentage to be applied.251

    Returns:
    tuple: A tuple containing the discount amount and the final price after discount.
    """  
    price = float(price)
    discount_percent = float(discount_percent)
    discount_amount = (discount_percent / 100) * price  
    final_price = price - discount_amount
    if discount_percent >= 20:
        return discount_amount, final_price
    else:
        return 0.0, price


result = calculate_discount(input("Enter the price: "),input("Enter the discount percent: "))
print("Discount amount:", result[0])
print("Final price:", result[1])