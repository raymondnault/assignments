'''

Raymond Nault
Chapter 9: Classes

'''

# testing to see how hard it is to win 4 number lottery

my_ticket = [48, 18, 29, 40]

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
    attempts = 0
    while True:
        lottery.generate_numbers()
        attempts += 1
        if set(my_ticket) == set(lottery.get_numbers()):
            break
    print(f"It took {attempts} attempts to win the lottery with ticket {my_ticket}.")