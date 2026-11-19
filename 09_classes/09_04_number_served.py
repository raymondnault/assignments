'''

Raymond Nault
Chapter 9: Classes

'''

# adding number served attribute to the class

class Restaurant:
    '''Modeling a restaurant'''
    def __init__(self, restaurant_name, cusine_type, location, price_range):
        self.restaurant_name = restaurant_name
        self.cusine_type = cusine_type
        self.location = location
        self.price_range = price_range
        self.number_served = 0


    def describe_restaurant(self):
        print(f'The restaurant name is {self.restaurant_name}')
        print(f'The price is {self.price_range}')
        print(f'Number served: {self.number_served}')

    def can_you_take_a_date(self):
        if self.price_range < 25:
            print(f"Don't embarass yourself, it's too expensive!")
        else:
            print(f"You can afford to take her to {self.restaurant_name}.")

ev_restaurant = Restaurant('Taqueria del Mundo', 'Mexican Food', 'New Brunswick', 30)
ev_restaurant.can_you_take_a_date()
ev_restaurant.describe_restaurant()
ev_restaurant.number_served = 50
ev_restaurant.describe_restaurant()