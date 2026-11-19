'''

Raymond Nault
Chapter 9: Classes

'''

# adding a couple more restaurants to the program

class Restaurant:
    '''Modeling a restaurant'''
    def __init__(self, restaurant_name, cusine_type, location, price_range, michelin_star_rating):
        self.restaurant_name = restaurant_name
        self.cusine_type = cusine_type
        self.location = location
        self.price_range = price_range
        self.michelin_star_rating = michelin_star_rating

    def describe_restaurant(self):
        print(f'The restaurant name is {self.restaurant_name}')
        print(f'The price is {self.price_range}')

    def can_you_take_a_date(self):
        if self.price_range > 50:
            print(f"Don't embarass yourself, it's too expensive!")
        else:
            print(f"You can afford to take her to {self.restaurant_name}.")

ray_restaurant = Restaurant('Taqueria del Mundo', 'Mexican Food', 'New Brunswick', 30, 3)
second_restaurant = Restaurant('CiCi Shack', 'Soul Food', 'Philadelphia', 20, 0)
third_restaurant = Restaurant('Ichiban Steakhouse', 'Japanese Food', 'New York', 60, 2)

ray_restaurant.can_you_take_a_date()
second_restaurant.can_you_take_a_date()
third_restaurant.can_you_take_a_date()