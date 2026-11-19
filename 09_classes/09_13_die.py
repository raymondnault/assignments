'''

Raymond Nault
Chapter 9: Classes

'''

# creating a dice class, rolling it 10 times

from random import randint

class Die:
    def __init__(self, sides=6):
        self.sides = sides

    def roll_die(self):
       print(randint(1, self.sides))

six_sided_die = Die()
ten_sided_die = Die(10)
twenty_sided_die = Die(20)

for die in (six_sided_die, ten_sided_die, twenty_sided_die):
    for _ in range(10):
        die.roll_die()