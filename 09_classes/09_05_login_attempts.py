'''

Raymond Nault
Chapter 9: Classes

'''

# modeling a user with login attempts using a class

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

class UserWithLoginAttempts(User):
    def __init__(self, first_name, last_name, email):
        super().__init__(first_name, last_name, email)
        self.login_attempts = 0

    def increment_login_attempts(self):
        self.login_attempts += 1

    def reset_login_attempts(self):
        self.login_attempts = 0

user_with_attempts = UserWithLoginAttempts('Ray', 'Nault', 'raynault13@icloud.com')
user_with_attempts.increment_login_attempts()
user_with_attempts.increment_login_attempts()
print(f'Login attempts: {user_with_attempts.login_attempts}')
user_with_attempts.reset_login_attempts()
print(f'Login attempts after reset: {user_with_attempts.login_attempts}')