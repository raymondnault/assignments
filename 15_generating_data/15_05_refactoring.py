'''

Raymond Nault
Chapter 15: Generating Data

'''

# determining direction and distance for random walks using get_step() method

from turtle import distance

import matplotlib.pyplot as plt
from random_walk import RandomWalk

from random import choice

class RandomWalk:
    """Generate data for a random walk."""

    def __init__(self, num_points=5000):
        self.num_points = num_points

        # All walks start at (0, 0).
        self.x_values = [0]
        self.y_values = [0]

    def get_step(self):
        """Choose a direction and distance for one step."""
        direction = choice([1, -1])
        distance = choice([0, 1, 2, 3, 4])
        return direction * distance

    def fill_walk(self):
        """Calculate all the points in the walk."""
        while len(self.x_values) < self.num_points:
            x_step = self.get_step()
            y_step = self.get_step()

            # Reject steps that don't move.
            if x_step == 0 and y_step == 0:
                continue

            # Calculate the next position.
            x = self.x_values[-1] + x_step
            y = self.y_values[-1] + y_step

            self.x_values.append(x)
            self.y_values.append(y)
            # emphasize first and last points
        plt.scatter(0, 0, c='green', edgecolors='none', s=100)
        plt.scatter(self.x_values[-1], self.y_values[-1], c='red', edgecolors='none', s=100)

        # removing axes for a cleaner look
        plt.gca().get_xaxis().set_visible(False)
        plt.gca().get_yaxis().set_visible(False)
        plt.show()
        keep_running = input("Make another random walk? (y/n): ")
        if keep_running.lower() != 'y':
            return