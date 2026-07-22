#1. Use iter() and next() to manually loop through a list of 5 trending movies from BookMyShow and print each movie name one by one.

BookMyShow = ["Jawan","Singham","Uri","Dangal","PK"]


#manual iteration using iter() and next()
movie = iter(BookMyShow)

print(next(movie))  # Jawan
print(next(movie))  # Singham
print(next(movie))  # Uri
print(next(movie))  # Dangal
print(next(movie))  # PK


#===============================================================================================================>    


#2. Create a playlist of 6 songs (as a list of strings) and use enumerate() to print each song with its position like Spotify's tracklist (e.g., '1. Kesariya').

playlist = ["Kesariya","Blinding Lights","Shape of You","Believer","Excuses","Lover"]

for index,song in enumerate(playlist,start=1):
    print(f"'{index}. {song}'")    
    
    
    
#===============================================================================================================>   


#3. Given two lists — one of food items and one of prices — use zip() to print each food item with its price like a Zomato menu (e.g., 'Pizza - ₹250').

food_item = ["Pizza","Burger","Pasta","Fries"]
prices = [250,199,350,99]

for food,price in zip(food_item,prices):
    print(f"'{food} - {price}'")


#===============================================================================================================>   


#4. Write a generator function called insta_posts_generator(posts) that takes a list of Instagram post captions and yields one caption at a time.
# Use next() to get and print the next post caption each time until all captions are printed.
# <br><br><em><strong>Hint:</strong> Use the yield keyword inside your function and handle StopIteration when all posts are done.</em>


def insta_posts_generator(posts):
    for post in posts:
        yield post


posts = [
    "Enjoying the sunset",
    "Coffee time",
    "Workout completed",
    "Vacation vibes"
]

post_generator = insta_posts_generator(posts)

try:
    while True:
        print(next(post_generator))
except StopIteration:
    print("No more posts available.")

#===============================================================================================================>

#5. Build a generator function called cashback_generator(transactions) that takes a list of Paytm transaction amounts and yields 5% cashback for each transaction.
# Print out the cashback values for all transactions.   

# Generator function
def cashback_generator(transactions):
    for amount in transactions:
        yield amount * 0.05


# List of Paytm transactions
transactions = [500, 1000, 750, 200]

# Create generator
cashback = cashback_generator(transactions)

# Print cashback for all transactions
for money in cashback:
    print("Cashback: ₹", money)

#===============================================================================================================>

