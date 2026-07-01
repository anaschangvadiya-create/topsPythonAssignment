#1.Declare four variables in Python: one integer (number of followers), one float (average rating), one string (your favorite app's name), and one boolean (is_premium_user).
#  Print each variable and its type using the type() function.


number_of_followers = 10000
average_rating = 4.5
fav_app = "Instagram"
is_premium_user = True


print("Number of followers :", number_of_followers)
print(type(number_of_followers))

print("Average rating :", average_rating)
print(type(average_rating))

print("Favorite app is :",fav_app)
print(type(fav_app))

print("Is premium user :", is_premium_user)
print(type(is_premium_user))

#=========================================================================================================

#2 Write a Python program that takes a user's input for the price of a Zomato order as a string, 
# converts it to a float using type casting, adds 18% GST, and prints the final bill amount.


price = (input("Enter the price of the order : "))  # input from user in string 

price_float = (float(price)) # type casting 
gst=0.18

print("Float price :" , price_float)

print("Gst is :" ,int( price_float*gst))

print("Final bill amount :", (price_float)   + (price_float*gst))


#===========================================================================================================================

#3.Given a list of strings representing product prices from Flipkart, like ['199.99', '299.50', '150'],
#  convert all to floats and calculate the total cart value.


price = ['199.99' , '299.50' , '150']


prices = list(map(float,price))
total= float(sum(prices))

print( "The list of prices is :",prices)
print("The total cart value is :" ,total)

#=====================================================


#4 Build a function is_discount_applicable(order_amount) that takes a float and returns True if the amount is greater than 500, otherwise False. 
#Print the result for order amounts 450 and 750.

def is_discount_applicable(order_amount):
  if (order_amount>500):
    print("true")
  else:
    print("false")

is_discount_applicable(450)
is_discount_applicable(750) 


#=================================================================#


# 5 .You received a dataset of ratings as strings from Spotify: ['4.5', '3.0', '5', '4.2']. 
# Use type casting to convert these to floats, 
# then find and print the highest rating.<br><br><em><strong>Hint:</strong> Use the float() function inside a loop or list comprehension.</em


rating = ['4.5', '3.0', '5', '4.2']

ratings = []

for i in rating:
    ratings.append(float(i))

print(list(map(float,rating)))
print("The Highest Rating :" ,max(ratings))

    
#====================================================================================#



