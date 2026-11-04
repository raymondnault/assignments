'''

Raymond Nault
Chapter 8: Functions

'''

# building my profile

def build_profile(first, last, **user_info):
    '''Build a dictionary containing everything we know about a user.'''
    user_info['first_name'] = first
    user_info['last_name'] = last
    return user_info

user_profile = build_profile('raymond', 'nault', location='milltown', age=21, school='albright college')
print(user_profile)