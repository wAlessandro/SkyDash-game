from sprite_uploader import SPRITE
from objects import Player, Background
from configs import *
from tkinter import *
from time import sleep
from configs import *

class Window(Tk):
    def __init__(self, screenName = None, baseName = None, className = "Tk",
    useTk = True, sync = False, use = None):
        super().__init__(screenName, baseName, className, useTk, sync, use)
        self.title("Sky Dash")
        self.geometry(f"{SCREEN_WIDTH}x{SCREEN_HEIGHT}")
        self.canvas = Canvas(
            self,
            width=SCREEN_WIDTH,
            height=SCREEN_HEIGHT,
            )
        self.canvas.pack()
        self.PLAYER_SPRITERIGHT = PhotoImage(file=SPRITE["naveright"])
        self.PLAYER_SPRITEUP = PhotoImage(file=SPRITE["naveup"])
        self.PLAYER_SPRITEBOOST = PhotoImage(file=SPRITE["naveboost"])
        self.BACKGROUND_IMAGE = PhotoImage(file=SPRITE["background"])
        self.MEDIUMCLOUD_SPRITE = PhotoImage(file=SPRITE["nuvem1"])
        self.SMALLCLOUD_SPRITE = PhotoImage(file=SPRITE["nuvem2"])
        self.BIGCLOUD_SPRITE = PhotoImage(file=SPRITE["nuvem3"])
        self.TWOCLOUDS_SPRITE = PhotoImage(file=SPRITE["nuvens4"])

        self.background = Background(self.canvas, self.BACKGROUND_IMAGE)
        

        self.player = Player(self.canvas, self.PLAYER_SPRITERIGHT)

        while True:
            self.px, self.py = self.canvas.coords(self.player.get())
            # self.playerx, playery = self.px + self.PLAYER_SPRITERIGHT.width() / 2, 
            self.bind("<Key>", lambda event: self.player_moving(event))
            self.background.animate(PLAYER_SPEED)
            self.border_colide()
            
            self.update()
            sleep(0.006)
    def player_moving(self, event):
        if event.keysym == "w":
            self.player.change_sprite(self.PLAYER_SPRITEUP)
            self.player.move(0, -PLAYER_SPEED)
        elif event.keysym == "s":
            self.player.change_sprite(self.PLAYER_SPRITEUP)
            self.player.move(0, PLAYER_SPEED)
        elif event.keysym == "a":
            self.player.change_sprite(self.PLAYER_SPRITEUP)
            self.player.move(-PLAYER_SPEED, 0)
        elif event.keysym == "d":
            self.player.change_sprite(self.PLAYER_SPRITERIGHT)
            self.player.move(PLAYER_SPEED, 0)
        elif event.keysym == "space":
            self.player.change_sprite(self.PLAYER_SPRITEBOOST)
            self.player.move(PLAYER_SPEED * 2, 0)
    def border_colide(self):
        if self.px + self.PLAYER_SPRITERIGHT.width() / 2 >= self.canvas.winfo_width():
            self.canvas.move(self.player.get(), -PLAYER_SPEED, 0)
            self.background.animate(PLAYER_SPEED * 2)
        elif self.px - self.PLAYER_SPRITERIGHT.width() / 2 <= 0:
            self.canvas.move(self.player.get(), PLAYER_SPEED, 0)
        elif self.py + self.PLAYER_SPRITERIGHT.height() / 2 >= self.canvas.winfo_height():
            self.canvas.move(self.player.get(), 0, -PLAYER_SPEED)
        elif self.py - self.PLAYER_SPRITERIGHT.height() / 2 <= 0:
            self.canvas.move(self.player.get(), 0, PLAYER_SPEED)
        self.update()
        
        
if __name__ == "__main__":
    Window()