import random
import sys
from enum import Enum

import pygame
from pygame import Vector2

from Game.Car import Car
from Game.Map import Map
from Game.MathGenerator import MathGenerator
from utils.assets_manager import assetsManager
from utils.util import utils

from screens.Game import Game
from utils.Button import Button

class GameState(Enum):
    WAIT = 1
    PLAY = 2
    GAME_OVER = 3

class MainGame(Game):
    def __init__(self,selectCar,difficult):
        self.buttons = []
        self.selectCar = selectCar
        self.difficult = difficult
        self.buttons.append(Button(0, Vector2(5, 20), "Menu", Vector2(1.5, 1.4),utils.font16))
        self.buttons.append(Button(1, Vector2(5, 70), "Restart", Vector2(1.5, 1.4),utils.font16))
        self.score = 0
        self.map = Map()
        self.playercar = Car(utils.getPath("player1-path.txt"),selectCar)
        self.enemyCar = Car(utils.getPath("player2-path.txt"),assetsManager.getRandomCar(),isEnemy=True,difficult=difficult)

        self.mathGenerator = MathGenerator()
        self.mathBtns = []
        self.mathText = ""
        self.gameOverText = ""

        self.countDown = 4
        self.gameState = GameState.WAIT
        self.playercar.update()
        self.enemyCar.update()
        self.score = 0

    def update(self):
        if self.gameState == GameState.WAIT:
            self.countDown -= utils.deltaTime()
            if self.countDown <= 1:
                self.countDown = 1
                self.gameState = GameState.PLAY
                self.newProblem()
            return
        if self.gameState == GameState.GAME_OVER:
            return
        playerResult = self.playercar.update()
        enemyResult = self.enemyCar.update()
        if playerResult:
            self.gameOverText = "Player win!"
            self.gameState = GameState.GAME_OVER
            utils.saveScore(self.score)
        if enemyResult:
            self.gameOverText = "Enemy win!"
            self.gameState = GameState.GAME_OVER
            utils.saveScore(self.score)

    def draw(self):
        self.map.draw()
        self.playercar.draw()
        self.enemyCar.draw()
        for btn in self.buttons:
            btn.draw()
        if self.gameState == GameState.WAIT:
            utils.drawText(Vector2(utils.width/2,200),str(int(self.countDown)),(255,255,255),utils.font48)
        elif self.gameState == GameState.PLAY:
            textWidth,textHeight = utils.font60.render(self.mathText,(255,255,23),True).get_size()
            utils.drawText(Vector2(utils.width / 2 - textWidth/2, 200),
                           self.mathText,
                           (255, 255, 255),
                           utils.font60)
            for btn in self.mathBtns:
                btn.draw()
        elif self.gameState == GameState.GAME_OVER:
            textWidth, textHeight = utils.font60.render(self.gameOverText, (255, 255, 23), True).get_size()
            utils.drawText(Vector2(utils.width / 2 - textWidth / 2, 200),
                           self.gameOverText,
                           (255, 23, 23),
                           utils.font60)
            textWidth, textHeight = utils.font60.render("Score: " + str(self.score), (255, 255, 23), True).get_size()
            utils.drawText(Vector2(utils.width / 2 - textWidth / 2, 300),
                           "Score: " + str(self.score),
                           (23, 233, 233),
                           utils.font60)

    def onKeyDown(self, key):
        pass

    def newProblem(self):
        self.mathGenerator.generate_problem()
        self.mathText = f"{self.mathGenerator.num1} {self.mathGenerator.op_symbol} {self.mathGenerator.num2} = ?"
        self.mathBtns = []
        results = self.mathGenerator.generate_wrong_results()
        x = 430
        y = 300
        for result in results:
            self.mathBtns.append(Button(0, Vector2(x, y), str(result), Vector2(1.5, 1.5),utils.font24))
            x += 100

    def onKeyUp(self, key):
        pass

    def onMouseDown(self, event):
        mouseX,mouseY = pygame.mouse.get_pos()
        print(mouseX,mouseY)
        for btn in self.mathBtns:
            btn.onMouseDown()
            if btn.clicked:
                if str(btn.text) == str(self.mathGenerator.result):
                    self.newProblem()
                    self.playercar.increaseSpeed()
                    self.score += 100
                else:
                    self.newProblem()
                    self.playercar.decreaseSpeed()

        for button in self.buttons:
            button.onMouseDown()
            if button.clicked:
                if button.id == 0:
                    from screens.MainMenu import MainMenu
                    utils.currentScreen = MainMenu()
                    break
                if button.id == 1:
                    self.__init__(self.selectCar,self.difficult)
                    break


    def onMouseUp(self, event):
        for btn in self.mathBtns:
            btn.onMouseUp()
        for button in self.buttons:
            button.onMouseUp()

    def onMouseWheel(self, event):
        pass


