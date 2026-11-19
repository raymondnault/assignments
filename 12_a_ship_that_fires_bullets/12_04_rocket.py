'''

Raymond Nault
Chapter 12: A Ship That Fires Bullets

'''

# making game with chracter at center of screen

import sys

import pygame

from settings import Settings

from ship import Ship

from alien_invasion import AlienInvasion

if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()