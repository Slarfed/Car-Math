
from pygame import Vector2
from utils.util import utils


from utils.assets_manager import assetsManager
from pytmx import load_pygame, TiledTileLayer


class Map:
    def __init__(self):
        # Getting / Importing the map
        self.tmxdata = load_pygame("assets/map.tmx")
        self.tileSize = Vector2(48, 48)
        self.ti = self.tmxdata.get_tile_image_by_gid

        self.gameObjects = []

    def draw(self):
        for layer in self.tmxdata.visible_layers:
            if isinstance(layer, TiledTileLayer) and layer.visible:
                for x, y, gid, in layer:
                    tile = self.ti(gid)
                    if tile:
                        image = self.tmxdata.get_tile_image_by_gid(gid)
                        posX = x * self.tileSize.x
                        posY = y * self.tileSize.y
                        utils.screen.blit(image, (posX , posY ))
