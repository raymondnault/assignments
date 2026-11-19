'''

Raymond Nault
Chapter 9: Classes

'''

# modeling an ice cream stand with a class

class IceCreamStand:
    def __init__(self, name, flavors):
        self.name = name
        self.flavors = flavors

    def display_flavors(self):
        print(f'{self.name} offers the following flavors:')
        for flavor in self.flavors:
            print(f'- {flavor}')

ice_cream_stand = IceCreamStand('Ray\'s Ice Cream', ['vanilla', 'chocolate', 'strawberry'])
ice_cream_stand.display_flavors()