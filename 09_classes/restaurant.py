# creating a restaurant class through FoodPlace

class FoodPlace:
    '''Modeling a restaurant'''
    def __init__(self, restaurant_name, cusine_type, location, price_range):
        self.restaurant_name = restaurant_name
        self.cusine_type = cusine_type
        self.location = location
        self.price_range = price_range

    def open_restaurant(self):
        print(f"{self.restaurant_name} is now open!")


    def describe_restaurant(self):
        print(f'The restaurant name is {self.restaurant_name}')
        print(f'The price is {self.price_range}')

    def can_you_take_a_date(self):
        if self.price_range < 25:
            print(f"Don't embarass yourself, it's too expensive!")
        else:
            print(f"You can afford to take her to {self.restaurant_name}.")

ev_restaurant = FoodPlace('Taqueria del Mundo', 'Mexican Food', 'New Brunswick', 30)
ev_restaurant.can_you_take_a_date()