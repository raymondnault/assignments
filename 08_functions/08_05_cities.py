'''

Raymond Nault
Chapter 8: Functions

'''

# function to describe a city with its country

def describe_city(city, country='USA'):
    print(f'{city} is in {country}')

describe_city('New York')
describe_city('Paris', 'France')
describe_city('Los Angeles')
describe_city('Tokyo', 'Japan')
describe_city('Miami')
describe_city('London', 'UK')