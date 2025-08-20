import pygame
from pygame import Vector2

from screens.Game import Game
from screens.MainGame import MainGame
from utils.Button import Button
from utils.assets_manager import assetsManager
from utils.util import utils


class MainMenu(Game):
    def __init__(self):
        pygame.mouse.set_visible(True)
        self.buttons = []

        self.buttons.append(Button(0, Vector2(300, 200),"Start",Vector2(3,2)))
        self.buttons.append(Button(1, Vector2(300, 300), "High Scores", Vector2(3, 2)))
        self.buttons.append(Button(3, Vector2(300, 400), "Quit", Vector2(3, 2)))

        x = 800
        y = 300
        self.buttons.append(Button(4, Vector2(x - 65, y + 60), "<<", Vector2(0.8, 0.8)))
        self.buttons.append(Button(5, Vector2(x + 140, y + 60), ">>", Vector2(0.8, 0.8)))

        self.buttons.append(Button(6, Vector2(x - 65, y + 260), "<<", Vector2(0.8, 0.8)))
        self.buttons.append(Button(7, Vector2(x + 140, y + 260), ">>", Vector2(0.8, 0.8)))

        self.selectCar = 3

        self.diffs = ["easy","normal","hard"]
        self.selectDif = 1

    def update(self):
        pass

    def draw(self):
        carImg = pygame.transform.scale(assetsManager.get("car" + str(self.selectCar)),(80,160))
        utils.screen.blit(carImg,(825,300))
        utils.drawText(Vector2(825,560),self.diffs[self.selectDif],(233,233,233),utils.font24)
        for button in self.buttons:
            button.draw()

    def onKeyDown(self, key):
        pass

    def onKeyUp(self, key):
        pass

    def onMouseDown(self, event):
        for button in self.buttons:
            button.onMouseDown()
            if button.clicked:
                if button.id == 4:
                    self.selectCar -= 1
                    if self.selectCar < 1:
                        self.selectCar = 6
                    break
                if button.id == 5:
                    self.selectCar += 1
                    if self.selectCar > 6:
                        self.selectCar = 1
                    break
                if button.id == 6:
                    self.selectDif -= 1
                    if self.selectDif < 0:
                        self.selectDif = 2
                    break
                if button.id == 7:
                    self.selectDif += 1
                    if self.selectDif > 2:
                        self.selectDif = 0
                    break
                if button.id == 0:
                    car = assetsManager.get("car" + str(self.selectCar))
                    diff = self.diffs[self.selectDif]
                    utils.currentScreen = MainGame(car,diff)
                    break
                if button.id == 1:
                    from screens.HighScores import HighScores
                    utils.currentScreen = HighScores()
                    break
                if button.id == 3:
                    exit(1)

    def onMouseUp(self, event):
        for button in self.buttons:
            button.onMouseUp()


