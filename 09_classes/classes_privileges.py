class Privileges:
    def __init__(self, privileges=[]):
        self.privileges = privileges
    
    def show_privileges(self):
        print("Privileges:")
        for privilege in self.privileges:
            print(f"- {privilege}")

class User:
    def __init__(self, first_name, last_name, email):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email

    def describe_user(self):
        print(f'User: {self.first_name} {self.last_name}')
        print(f'Email: {self.email}')

    def greet_user(self):
        print(f'Hello, {self.first_name} {self.last_name}!')

user = User('Ray', 'Nault', 'raynault13@icloud.com')
user.describe_user()
user.greet_user()