'''

Raymond Nault
Chapter 9: Classes

'''

# creating a lottery program

import random

class Lottery:
    def __init__(self):
        self.numbers = []

    def generate_numbers(self):
        self.numbers = random.sample(range(1, 50), 4)

    def get_numbers(self):
        return self.numbers

    def __str__(self):
        return "Lottery numbers: " + ", ".join(map(str, self.numbers))

if __name__ == "__main__":
    lottery = Lottery()
    lottery.generate_numbers()
    print(lottery)
    print("Lottery numbers (using get_numbers):", lottery.get_numbers())