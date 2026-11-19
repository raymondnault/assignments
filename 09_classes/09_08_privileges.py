'''

Raymond Nault
Chapter 9: Classes

'''

# modeling privileges with a class

class Admin:
    def __init__(self, name):
        self.name = name
        self.privileges = ['can add post', 'can delete post', 'can ban user']

    def show_privileges(self):
        print(f'{self.name} has the following privileges:')
        for privilege in self.privileges:
            print(f'- {privilege}')

admin = Admin('Raymond')
admin.show_privileges()

class Privileges:
    def __init__(self, privileges=[]):
        self.privileges = privileges
    
    def show_privileges(self):
        print("Privileges:")
        for privilege in self.privileges:
            print(f"- {privilege}")