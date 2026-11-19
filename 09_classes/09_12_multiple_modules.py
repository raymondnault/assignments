'''

Raymond Nault
Chapter 9: Classes

'''

# importing admin, privileges, and user classes from another file

from admin import Admin, Privileges, User

admin = Admin('Raymond')
admin.show_privileges()

privileges = Privileges(['can add post', 'can delete post'])
privileges.show_privileges()

user = User('Ray', 'Nault', 'raynault13@icloud.com')
user.describe_user()
user.greet_user()