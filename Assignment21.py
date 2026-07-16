# #1 Create a Python class called Product with a method get_discount() that returns 0. 
# # Write a subclass called Electronics that overrides get_discount() to return 10.


class product:
    def get_discount(self):
        return 0

class Electronics(product):
    def get_discount(self):
        return 10
    
a=Electronics()
print(a.get_discount())

#====================================================================================

# 2.Build a class FoodOrder with a method calculate_total() that returns the base price. 
# Create a subclass ZomatoOrder that overrides calculate_total() to add a 5% delivery charge.


class FoodOrder:
    def calculate_total(self):
        return 200

class ZomatoOrder(FoodOrder):
    def calculate_total(self):
        base_price = super().calculate_total()
        return (base_price + base_price*0.05)


b=ZomatoOrder()
print(b.calculate_total())


#==========================================================================================

#3 Write a function show_bonus(employee) that takes any object with a bonus() method and prints the result. 
# Test it with two classes: Influencer (bonus returns 2000) and BrandManager (bonus returns 5000), demonstrating polymorphism.



class Influencer:
     def bonus(self):
        return 2000


class BrandManager:
     def bonus(self):
        return 5000

def show_bonus(employee):
     print(employee.bonus())


i=Influencer()
show_bonus(i)

b=BrandManager()
show_bonus(b)
 
#=============================================================================================

#4.Given this code: class User: def get_status(self): return 'active' class PremiumUser(User): pass. 
# Update PremiumUser to override get_status() so it returns 'premium'. Then, create one User and one PremiumUser and print their statuses.
# <br><br><em><strong>Hint:</strong> Use the same method name in both classes to override.</em>



class User:
    def get_status(self):
        return "active"


class PremiumUser(User):
    def get_status(self):
        return 'premium'


u = User()
print(u.get_status())

p = PremiumUser()
print(p.get_status())


#=============================================================================================