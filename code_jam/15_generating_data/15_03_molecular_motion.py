'''

Raymond Nault
Chapter 15: Generating Data

'''

# replacing ax.scatter with ax.plot

import matplotlib.pyplot as plt
from random_walk import RandomWalk

# Make a random walk.
rw = RandomWalk(5000)
rw.fill_walk()

# Plot the points in the walk.
plt.style.use('classic')
fig, ax = plt.subplots(figsize=(15,9))
ax.plot(rw.x_values, rw.y_values, linewidth=1)
ax.set_aspect('equal')

import matplotlib.pyplot as plt

from random_walk import RandomWalk

# making new walks, as long as program is active

while True:
    # making random walk
    rw = RandomWalk(5000)
    rw.fill_walk()

    # plot the points in the walk
    plt.style.use('classic')
    fig, ax = plt.subplots(figsize=(15,9))
    point_numbers = list(range(rw.num_points))
    ax.plot(rw.x_values, rw.y_values, c='blue', linewidth=1)
    ax.set_aspect('equal')

# emphasize first and last points
    ax.scatter(0, 0, c='green', edgecolors='none', s=100)
    ax.scatter(rw.x_values[-1], rw.y_values[-1], c='red', edgecolors='none', s=100)

# removing axes for a cleaner look
    ax.get_xaxis().set_visible(False)
    ax.get_yaxis().set_visible(False)

    plt.show()
    keep_running = input("Make another random walk? (y/n): ")
    if keep_running.lower() != 'y':
        break