'''

Raymond Nault
Chapter 8: Functions

'''

# building a car profile

def build_car(make, model, color, **car_info):
    car_info['make'] = make
    car_info['model'] = model
    car_info['color'] = color
    return car_info

car = build_car('subaru', 'outback', color='blue')
print(car)
