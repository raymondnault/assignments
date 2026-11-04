'''

Raymond Nault
Chapter 8: Functions

'''

# chose a program/function to style as described in previous modules
import make_album
from make_album import make_album

print(make_album('J Cole', 'The Fall Off'))
print(make_album('Kendrick Lamar', 'Mr. Morale & the Big Steppers'))
print(make_album('Jay-Z', 'The Black Album'))

from make_album import make_album as ma
print(ma('J Cole', 'The Fall Off'))
print(ma('Kendrick Lamar', 'Mr. Morale & the Big Steppers'))
print(ma('Jay-Z', 'The Black Album'))

from make_album import *
print(make_album(*('J Cole', 'The Fall Off')))
print(make_album(*('Kendrick Lamar', 'Mr. Morale & the Big Steppers')))
print(make_album(*('Jay-Z', 'The Black Album')))