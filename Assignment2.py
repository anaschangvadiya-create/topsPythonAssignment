#1.Create three variables in Python: user_name, fav_app, and daily_usage_hours. Assign your own name, your favorite app (like Instagram or Zomato), and how many hours you use it daily.
#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------#
user_name = "Anas"
fav_app = "Instagram"
daily_usage_hours = 2

print("User name :", user_name)
print("Favorite app is : " , fav_app)
print("Daily Usage Hours :", daily_usage_hours)

#================================================================================================#

#2.Write a Python script that declares variables for product_name, price, and is_available to represent an item on Flipkart. Print each variable and its data type using the type() function.
#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------#

product_name= "laptop"
price=50000
is_available = True

print("Product name :", product_name)
print("Price :", price)
print("Is available :", is_available)

print(type(product_name))
print(type(price))
print(type(is_available))   

#==================================================================#

#3.Demonstrate the difference between single-line and multi-line comments in Python by writing a script that explains how a Spotify playlist recommendation system might work.
#Use # for single-line and triple quotes for multi-line comments.


"""
Spotify Playlist Recommendation System

This program demonstrates how a music recommendation system might work.
It checks a user's favorite music genre and recommends
a suitable Spotify playlist.

This is a multi-line comment (or documentation string).
It is used to explain the overall purpose of the program.
"""




# Store the user's favorite music genre
favorite_genre = "classical"

# Recommend a playlist based on the user's favorite genre
if favorite_genre == "Pop":
    print("Recommended Playlist: Today's Top Hits ")

elif favorite_genre == "Rock":
    print("Recommended Playlist: Rock Classics ")

elif favorite_genre == "Hip-Hop":
    print("Recommended Playlist: RapCaviar ")

elif favorite_genre == "Classical":
    print("Recommended Playlist: Peaceful Piano ")

else:
    # If the genre is not available, recommend a general playlist
     print("Recommended Playlist: Discover Weekly 🎧")


#================================================================================#

#4.Create variables for order_total, delivery_region, and discount_percent to represent a Zomato order. 
# Follow Python naming conventions and print a sentence using all three variables, like 'Order from [region] totals ₹[order_total] with [discount_percent]% discount.'

#-----------------------------------------------------------------------------------------------------------------------------------------------------------------#

# Create variables
order_total = 850
delivery_region = "Ahmedabad"
discount_percent = 20

# Print the sentence
print(f"Order from {delivery_region} totals ₹{order_total} with {discount_percent}% discount.")

#5   Write a Python script that intentionally mixes tabs and spaces for indentation, then fix the script so it runs without errors.
# <br><br><em><strong>Hint:</strong> Use only spaces for indentation, as per Python's best practices.</em>



#With error of tabs and indention :
#----------------------------------#

#  a=13  ===> it show error of indentation in the program
#         print(a)  ====> it show error of indentation in the program


#Withoput  error of indentation :
#----------------------------#
x=13
print(x)

#==================================================================================================================================#

