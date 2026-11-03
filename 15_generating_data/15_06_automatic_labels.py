'''

Raymond Nault
Chapter 15: Generating Data

'''

# Automatic labeling of first and last points in a random walk plot

from random import randit

class Die:
    '''A class representing a single die.'''

def __init__(self, num_sides=6):
        self.num_sides = num_sides

    def roll(self):
        return randit(1, self.num_sides)
