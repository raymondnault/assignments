class Dog:
    '''attempting to model a dog'''

    def display_info(self):
        print(f"my dog's name is {self.name}.")
        print(f"my dog's age is {self.age} years old,")

    def __init__(self, name, age):
        ''' name and age attributes for the dog'''
        self.name = name
        self.age = age

    def sit(self):
        '''simulate the dog sitting'''
        print(f"{self.name} is now sitting.")

    def roll_over(self):
        '''simulate the dog rolling over'''
        print(f"{self.name} rolled over!")
