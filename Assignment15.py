#1. Write a Python function safe_divide(a, b) that returns the result of a divided by b, and handles ZeroDivisionError by returning the string 'Cannot divide by zero'.

def safe_divide(a, b):
    try:
        return a/b
    except ZeroDivisionError:
        return 'Cannot divide by zero'

print(safe_divide(10, 2))
print(safe_divide(10, 0))


#========================================================================================>

#2. Simulate a Zomato-style rating system: ask the user for number of reviews and total stars, then calculate average rating.
#  Use try-except to handle invalid (non-numeric) input and print an error message if input is not a number.
# <br><br><em><strong>Hint:</strong> Use input() and int() conversion inside a try block.</em>

try:
    reviews = int(input("Enter the number of reviews: "))
    stars = int(input("Enter the total stars:"))
    print(f"average rating is: {stars/reviews}")

except ValueError:
    print("Error:Please enter a valid number.")

except ZeroDivisionError:
    print("Error:number is Not Zero.")


#========================================================================================>


#3.Create a function get_playlist_duration(songs) that takes a list of song durations (in seconds) and returns the total duration in minutes. 
# Raise a custom exception InvalidDurationError if any duration in the list is negative.
# <br><br><em><strong>Hint:</strong> Define your own exception class by subclassing Exception.</em>

# Custom Exception
class InvalidDurationError(Exception):
    pass

# Function
def get_playlist_duration(songs):
    try:
        for song in songs:
            if song < 0:
                raise InvalidDurationError("Song duration cannot be negative.")

        return sum(songs) / 60

    except InvalidDurationError as e:
        print("Error:", e)


# Test Cases
print(get_playlist_duration([20, 40, 60, 120, 145, 256]))
print(get_playlist_duration([60]))
print(get_playlist_duration([20, -40, 60]))

#===========================================================================================>

#4. Build a Flipkart-style order summary: ask the user for item price and quantity, then calculate and print total price.
#  Use try-except-else-finally blocks to handle ValueError for invalid input, print the total if successful, 
# and always print 'Thank you for shopping!' in the finally block


try:
    price = int(input("Enter the Item price:"))
    quantity = int(input("Enter the quantity:"))

    total = price * quantity    
    print(f"total price is: {total}")
    
except ValueError:
    print("Error:Please enter a valid number.")

else:
    print("Order placed successfully.")

finally:
    print("Thank you for shopping!")



#===========================================================================================>





#5. Use ChatGPT or Copilot to generate a Python code snippet that asks for two numbers and divides them, 
# handling both ZeroDivisionError and ValueError. Paste the generated code, run it, and write one line about what you learned from the AI's approach.


try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    result = num1 / num2
    print("Result:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero.")

except ValueError:
    print("Error: Please enter valid numeric values.")
    
    
# 1 . I learned that AI uses try-except blocks to handle different errors clearly and safely. 
# 2 . I learned how to handle both ZeroDivisionError and ValueError in one program.
# 3 . I learned that AI writes clean and organized code for error handling.
# 4 . I learned that using separate except blocks makes debugging easier.
# 5 . I learned that proper exception handling prevents the program from crashing.