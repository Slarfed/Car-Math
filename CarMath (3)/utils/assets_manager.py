import random

import pygame


# store all images here

class AssetsManager:
    def __init__(self):
        self.assets = {
            'button': pygame.image.load("assets/btn.png").convert_alpha(),
            'clickButton': pygame.image.load("assets/clickBtn.png").convert_alpha(),

            'car1': pygame.image.load("assets/car1.png").convert_alpha(),
            'car2': pygame.image.load("assets/car2.png").convert_alpha(),
            'car3': pygame.image.load("assets/car3.png").convert_alpha(),
            'car4': pygame.image.load("assets/car4.png").convert_alpha(),
            'car5': pygame.image.load("assets/car5.png").convert_alpha(),
            'car6': pygame.image.load("assets/car6.png").convert_alpha(),
        }

    def getRandomCar(self):
        ran = random.randint(1,6)
        return assetsManager.get("car" + str(ran))

    def get(self, key):
        return self.assets[key]


assetsManager = AssetsManager()
