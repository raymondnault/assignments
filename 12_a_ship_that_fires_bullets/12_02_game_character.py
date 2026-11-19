'''

Raymond Nault
Chapter 12: A Ship That Fires Bullets

'''

# adding game character to screen

import sys

import pygame

from settings import Settings

from ship import Ship

class AlienInvasion:
    '''overrall class to manage game assets and behavior'''

    def __init__(self):
        '''initialize game, create resources'''
        pygame.init()

        self.settings = Settings()
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Alien Invasion")
        self.bg_color = (0, 0, 255)  
        # blue background
        
        self.clock = pygame.time.Clock()
        self.settings = Settings()
        self.ship = Ship(self)

    def run_game(self):
        '''start main loop'''
        while True:
            # keyboard and mouse events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()

            # redraw screen during each pass through loop
            self.screen.fill(self.bg_color)
            self.ship.blitme()
            # make recent drawn screen visible
            pygame.display.flip()
            self.clock.tick(60)

if __name__ == '__main__':
    # game instance, then run the game
    ai = AlienInvasion()
    ai.run_game()