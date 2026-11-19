'''

Raymond Nault
Chapter 9: Classes

'''

# importing restaurant class from another file

from restaurant import FoodPlace

my_restaurant = FoodPlace('Taqueria del Mundo', 'Mexican Food', 'New Brunswick', 30)
print(my_restaurant.restaurant_name)
my_restaurant.describe_restaurant()
my_restaurant.can_you_take_a_date()
my_restaurant.open_restaurant()