'''

Raymond Nault
Chapter 8: Functions

'''

# importing make_album to call it using different approaches

import make_album
from make_album import make_album

make_album('J Cole', 'The Fall Off')
make_album('Kendrick Lamar', 'Mr. Morale & the Big Steppers')
make_album('Jay-Z', 'The Black Album')

from make_album import make_album as ma
ma('J Cole', 'The Fall Off')
ma('Kendrick Lamar', 'Mr. Morale & the Big Steppers')
ma('Jay-Z', 'The Black Album')

from make_album import *
make_album(*('J Cole', 'The Fall Off'))
make_album(*('Kendrick Lamar', 'Mr. Morale & the Big Steppers'))
make_album(*('Jay-Z', 'The Black Album'))