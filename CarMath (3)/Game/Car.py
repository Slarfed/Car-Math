import math
import random

import pygame

from Game.GameObject import GameObject
from utils.assets_manager import assetsManager
from utils.util import utils

from pygame.math import Vector2


class Car(GameObject):
    def __init__(self,path,carImg,isEnemy = False,difficult = "normal"):
        super().__init__(Vector2(0,0), carImg)
        self.currentPathIndex = 0
        self.path = path
        self.pos = Vector2(
            self.path[self.currentPathIndex].x - self.getRect().w/2,
            self.path[self.currentPathIndex].y - self.getRect().h/2
        )
        self.target = Vector2(self.pos.x, self.pos.y)

        self.speed = 0
        self.startAngle = 0
        self.angle = self.startAngle
        self.rotate()
        self.reduceSpeedTime = 0
        self.isEnemy = isEnemy
        self.difficult = difficult
        # if self.isEnemy:
        #     self.increaseSpeed()

    def update(self):
        self.reduceSpeedTime += utils.deltaTime()
        if self.reduceSpeedTime >= 3.0:
            self.reduceSpeedTime = 0
            if self.isEnemy:
                self.enemyMovement()
            else:
                self.decreaseSpeed()
        if utils.distance(self.pos.x, self.pos.y, self.target.x, self.target.y) < 5:
            self.currentPathIndex += 1
            if self.currentPathIndex > len(self.path) - 1:
                self.destroyFlag = True
                return True
            self.target = Vector2(
                self.path[self.currentPathIndex].x - self.getRect().w/2,
                self.path[self.currentPathIndex].y - self.getRect().h/2
            )
            self.calVel()
        self.calVel()
        self.movement()

        rotated_image, self.rotateRect = utils.rotate(self.img, self.angle, [self.getCenter().x, self.getCenter().y],
                                                      Vector2(0, 0))
        return False

    def enemyMovement(self):
        ran = random.randint(1, 10)
        m = 7
        if self.difficult == "normal":
            m = 7
        if self.difficult == "easy":
            m = 2
        if self.difficult == "hard":
            m = 10
        if ran < m:
            self.increaseSpeed()
        else:
            self.decreaseSpeed()
        if self.speed < 0.5:
            self.speed = 0.5

    def increaseSpeed(self):
        self.speed += 0.7

    def decreaseSpeed(self):
        self.speed -= 0.5
        if self.speed < 0:
            self.speed = 0

    def movement(self):
        self.pos = self.pos + self.vel

    def calVel(self):
        vDir = self.target - self.pos
        if vDir.length() > 0:
            vDir = vDir.normalize()
        self.vel = vDir * self.speed
        self.rotate()

    def rotate(self):
        dir = self.target - self.pos
        angle = math.degrees(math.atan2(dir.y, dir.x))
        self.angle = angle + 90

    def draw(self):
        rotated_image, self.rotateRect = utils.rotate(self.img, self.angle, [self.getCenter().x, self.getCenter().y],
                                                      Vector2(0, 0))
        utils.screen.blit(rotated_image, (self.pos.x, self.pos.y))

    def getDir(self):
        return self.target - self.pos

    # def getRect(self):
    #     return self.rotateRect
