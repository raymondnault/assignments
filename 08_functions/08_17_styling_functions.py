'''

Raymond Nault
Chapter 8: Functions

'''

# chose a program/function to style as described in previous modules

import make_album
from make_album import make_album

make_album('J Cole', 'The Fall Off', 24)
make_album('Kendrick Lamar', 'Mr. Morale & the Big Steppers', 18)
make_album('Jay-Z', 'The Black Album', 10)

from make_album import make_album as ma

ma('J Cole', 'The Fall Off', 24)
ma('Kendrick Lamar', 'Mr. Morale & the Big Steppers', 18)
ma('Jay-Z', 'The Black Album', 10)

from make_album import *
make_album('J Cole', 'The Fall Off', 24)
make_album('Kendrick Lamar', 'Mr. Morale & the Big Steppers', 18)
make_album('Jay-Z', 'The Black Album', 10)