#!/usr/bin/env python3
"""
Pygame demo: two sprites and a custom event to change their colour.
Press SPACE to trigger the colour change. ESC or window close to quit.
"""

import sys
import random
import pygame

WIDTH, HEIGHT = 640, 480
CHANGE_COLOR = pygame.USEREVENT + 1


class ColorSprite(pygame.sprite.Sprite):
    def __init__(self, pos, size=(80, 80), color=None):
        super().__init__()
        self.size = size
        self.color = color or self.random_color()
        self.image = pygame.Surface(self.size)
        self.image.fill(self.color)
        self.rect = self.image.get_rect(center=pos)

    def random_color(self):
        return (random.randint(50, 255), random.randint(50, 255), random.randint(50, 255))

    def change_color(self, color=None):
        self.color = color or self.random_color()
        self.image.fill(self.color)


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Sprites Colour Change Demo")
    clock = pygame.time.Clock()

    # Create two sprites placed apart
    s1 = ColorSprite((WIDTH // 3, HEIGHT // 2))
    s2 = ColorSprite((2 * WIDTH // 3, HEIGHT // 2))
    all_sprites = pygame.sprite.Group(s1, s2)

    font = pygame.font.SysFont(None, 24)
    info = font.render("Press SPACE to change sprite colours", True, (255, 255, 255))

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    # Post our custom event; could also use a timer
                    pygame.event.post(pygame.event.Event(CHANGE_COLOR))
            elif event.type == CHANGE_COLOR:
                for sprite in all_sprites:
                    sprite.change_color()

        screen.fill((30, 30, 30))
        all_sprites.draw(screen)
        screen.blit(info, (10, 10))
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
