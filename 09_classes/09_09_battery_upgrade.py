'''

Raymond Nault
Chapter 9: Classes

'''

# upgrading car battery method to electric car class

class Car:
    '''simple attempt to represent a car'''
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def get_descriptive_name(self):
        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()

    def read_odometer(self):
        print(f"This car has {self.odometer_reading} miles on it.")

    def update_odometer(self, mileage):
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You can't roll back an odometer!")

    def increment_odometer(self, miles):
        self.odometer_reading += miles

class ElectricCar(Car):
    '''represent aspects of a car, specific to electric vehicles'''
    def __init__(self, make, model, year):
        '''parent class, attributes specific to car'''
        super().__init__(make, model, year)
        self.battery = Battery()

    def describe_battery(self):
        '''describe battery size'''
        print(f"This car has a {self.battery.battery_size}-kwh battery.")

    def fill_gas_tank(self):
        '''electric cars don't have gas tanks'''
        print("This car doesn't have a gas tank.")

class Battery:
    '''attempt to model a battery'''
    def __init__(self, batterysize=40):
        self.battery_size = batterysize

    def describe_battery(self):
        '''battery size'''
        print(f"This car has a {self.battery_size}-kwh battery.")

    def get_range(self):
        '''print the range this battery provides'''
        if self.battery_size == 40:
            range = 150
        elif self.battery_size == 65:
            range = 225

        print(f"This car can go approximately {range} miles on a full charge.")

    def upgrade_battery(self):
        '''upgrade capacity to 65'''
        if self.battery_size < 65:
            self.battery_size = 65
        else:
            print("Battery is already upgraded.")


my_leaf = ElectricCar('nissan', 'leaf', 2024)
print(my_leaf.get_descriptive_name())
my_leaf.describe_battery()
my_leaf.battery.get_range()
my_leaf.battery.upgrade_battery()
my_leaf.describe_battery()
my_leaf.battery.get_range()