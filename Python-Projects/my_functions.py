# my_functions.py

def count_even_numbers(numbers):
    """
    Takes a list of integers as input and returns the count of even numbers in the list.
    
    Parameters:
        numbers (list): A list of integers
    
    Returns:
        int: The number of even integers in the list
    """
    # Initialize counter for even numbers
    count = 0
    
    # Loop through each number in the list
    for num in numbers:
        # Check if the number is even (divisible by 2 with no remainder)
        if num % 2 == 0:
            # Increment counter if even
            count += 1
    
    # Return the total count of even numbers
    return count


def calculate_discount(original_price, discount_percent):
    """
    Calculates the final price after applying a discount percentage.
    
    Parameters:
        original_price (float): The original price of the item
        discount_percent (float): The discount percentage (e.g., 20 for 20% off)
    
    Returns:
        float: The final price after discount
    """
    # Calculate the discount amount
    discount_amount = original_price * (discount_percent / 100)
    
    # Calculate the final price by subtracting discount from original price
    final_price = original_price - discount_amount
    
    # Return the final price
    return final_price



# Test calls for count_even_numbers function
print("Testing count_even_numbers function:")
print("-" * 40)

# Test 1: List with mix of even and odd numbers
test1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result1 = count_even_numbers(test1)
print("Test 1: " + str(test1))
print("Number of even numbers: " + str(result1))
print()

# Test 2: List with all odd numbers
test2 = [1, 3, 5, 7, 9]
result2 = count_even_numbers(test2)
print("Test 2: " + str(test2))
print("Number of even numbers: " + str(result2))
print()

# Test 3: List with all even numbers
test3 = [2, 4, 6, 8, 10, 12]
result3 = count_even_numbers(test3)
print("Test 3: " + str(test3))
print("Number of even numbers: " + str(result3))
print()


# Test calls for calculate_discount function
print("Testing calculate_discount function:")
print("-" * 40)

# Test 1: 20% off a $100 item
price1 = 100.0
discount1 = 20
result1 = calculate_discount(price1, discount1)
print("Test 1: Original price: $" + str(price1))
print("Discount: " + str(discount1) + "%")
print("Final price: $" + str(result1))
print()

# Test 2: 50% off a $80 item
price2 = 80.0
discount2 = 50
result2 = calculate_discount(price2, discount2)
print("Test 2: Original price: $" + str(price2))
print("Discount: " + str(discount2) + "%")
print("Final price: $" + str(result2))
print()

# Test 3: 10% off a $250 item
price3 = 250.0
discount3 = 10
result3 = calculate_discount(price3, discount3)
print("Test 3: Original price: $" + str(price3))
print("Discount: " + str(discount3) + "%")
print("Final price: $" + str(result3))
print()



