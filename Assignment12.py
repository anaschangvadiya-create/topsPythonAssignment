#1. Write a lambda function that takes a price in rupees and returns the price after adding 18% GST.
#  Test it on the prices 100, 250, and 500.

from functools import reduce
x = lambda x:x+x*(0.18)

print(x(100))
print(x(250))
print(x(500))

#=============================================================>

#2.Given a list of song titles from Spotify with extra spaces and inconsistent casing,
#  use map() and a lambda function to clean each title so that it is stripped of spaces 
# and converted to title case (e.g., ' shape OF you ' → 'Shape Of You').

song = [" shape OF you ", " Pal PAL " , " SHAPE OF You"]


Result = list(map(lambda x:x.strip().title(),song))
print(Result)

#=======================================================>


#3. Use filter() and a lambda function to extract only those Flipkart product names from a list 
# that start with the letter 'S' (case-insensitive).

product = ["Shoe ", "T- Shirt", "Shirt", "Shampo", "Jeans"]

result = list(filter(lambda x: x.lower().startswith("s"), product))

print(result)


#===============================================================>


#4. Given a list of order amounts from a Zomato cart [120, 340, 560, 80], use reduce()
#  from functools to calculate the total bill amount.


amounts = [120, 340, 560, 80]

Zomato_cart = (reduce(lambda x,y:x+y,amounts)) 

print(f"Zomato Cart Total : {Zomato_cart}")
#===========================================================>



#5.Use ChatGPT or Copilot to generate a Python code snippet that uses map(), filter(), and reduce()
#  together to process a list of numbers: first double each number, then filter to keep only numbers greaterthan 100,
#  and finally sum the result. Paste and test the generated code with the list [40, 60, 80, 120].

from functools import reduce
price = [40, 60, 80, 120]

Result1 = list(map(lambda x:x*2,price))
Result2 = list(filter(lambda x:x>100,Result1))
Result3 = reduce(lambda x,y:x+y,Result2)

print(f"double each number - {Result1}")
print(f"Greater then 100 is - {Result2}")
print(f"Sum Of Result (List) - {Result3}")



#=======================================================>


